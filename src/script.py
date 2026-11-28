import requests
import json
import time
import sys
import argparse
from collections import Counter
from pathlib import Path
from ratingSystem import score_loop

MAX_WAIT_SECONDS = 60
POLL_INTERVAL = 5

# json files for debugging as MusicBrainz API can get crowded easily
SRC_DIR = Path(__file__).parent
artist_json_path = SRC_DIR / "artist.json"
album_json_path = SRC_DIR / "album.json"
tracklist_json_path = SRC_DIR / "tracklist.json"

with artist_json_path.open("r", encoding="utf=8") as file:
    temp_artist_data = json.load(file)

with album_json_path.open("r", encoding="utf=8") as file:
    temp_album_data = json.load(file)
    
with tracklist_json_path.open("r", encoding="utf=8") as file:
    temp_tracklist_data = json.load(file)

# url params/metadata
fmt = "&fmt=json"
lmt = "&limit=100"
headers = {
    "User-Agent": "PersonalPythonScript/1.0 (https://mecil.neocities.org)"
}


# argparse
parser = argparse.ArgumentParser(description="Quickly calculate AOTY album rating based on weighted mean")

parser.add_argument("artistname", help='The name of the artist. Use "" quotes for spaces')
parser.add_argument("albumname", help='The name of the album. Use "" quotes for spaces')
parser.add_argument("-m", "--mecilscale", action="store_true", dest="mecil", help="Ratings follow a 0-10 scale")
parser.add_argument("-d", "--details", action="store_true", dest="details", help="Print all track scores after rating")

args = parser.parse_args()

ARTIST_NAME = args.artistname
ALBUM_NAME = args.albumname

# -- METHODS -- #
def findArtist(artist_name: str) -> str:
    url = f"https://musicbrainz.org/ws/2/artist/?query={artist_name}{fmt}{lmt}"
    
    try:
        response, data = poll(url)
        if data["artists"] == []:
            raise ValueError("Artist does not exist")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    first_artist = data["artists"][0]
    first_id = first_artist["id"]
    
    print(f"Found MBID: {first_id}")
    return str(first_id)

def findAlbumByArtist(album_name: str, artist_id: str) -> str:
    url = f"https://musicbrainz.org/ws/2/release-group?query=arid:{artist_id}%20AND%20releasegroup:%22{album_name}%22%20AND%20primarytype:album{fmt}"
    
    try:
        response, data = poll(url)
        if data["release-groups"] == []:
            raise ValueError("Album does not exist")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
            
    first_release_group = data["release-groups"][0]
    first_release_group_release = first_release_group["releases"][0]
    first_release_id = first_release_group_release["id"]
    
    print(f"Found MBID: {first_release_id}")
    return str(first_release_id)

def findAlbumTrackList(album_id: str) -> dict:
    track_lengths: dict = {}
    incomplete_durations: bool = False
    
    url = f"https://musicbrainz.org/ws/2/release/{album_id}?inc=recordings{fmt}"
    
    response, data = poll(url)
    
    first_media = data["media"][0]
    tracks = first_media["tracks"]
    
    for track in tracks:
        title = str(track["title"])
        length = 0 if track["length"] is None else int(track["length"]) 
                        
        track_lengths[title] = length
    
    counts = Counter(track_lengths.values())
    null_count = counts[0]
    
    if null_count > 0:
        print(f"NOTICE: Retreived with missing track durations. {null_count} / {len(track_lengths)} missing.")
        incomplete_durations = True
    
    return track_lengths, incomplete_durations


# -- HELPERS -- #
def poll(url: str):
    start_time = time.time()
    
    while time.time() - start_time < MAX_WAIT_SECONDS:
        try:
            response = requests.get(url, headers=headers, timeout=5)
            data = json.loads(response.text)
            
            if response.status_code == 200 and not "error" in data:
                print("Retrieved Data")
                break
            
        except requests.exceptions.RequestException:
            pass
            
        print(f"Server busy. Waiting {POLL_INTERVAL}s...")
        time.sleep(POLL_INTERVAL)
    
    else:
        print("Timed out waiting for server to become free.")
        sys.exit(1)
        
    return response, data

artist_id = findArtist(ARTIST_NAME)
album_id = findAlbumByArtist(ALBUM_NAME, artist_id)
tracklist, incomplete_durations = findAlbumTrackList(album_id)
score_loop(tracklist, args.mecil, args.details, incomplete_durations)
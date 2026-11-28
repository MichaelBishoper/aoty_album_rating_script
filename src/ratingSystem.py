import sys

RED = "\033[91m"
GREEN = "\033[92m"
BLUE = "\033[94m"
RESET = "\033[0m"

test_dict = {
    'Garden of Earthly Delights': 302600,
    'The Mayor of Simpleton': 238066,
    'King for a Day': 218000,
    'Here Comes President Kill Again': 214893,
    'The Loving': 251306,
    'Poor Skeleton Steps Out': 207866,
    'One of the Millions': 282533,
    'Scarecrow People': 252560,
    'Merely a Man': 206933,
    'Cynical Days': 197666,
    'Across This Antheap': 291706,
    'Hold Me My Daddy': 227866,
    'Pink Thing': 228160,
    'Miniature Sun': 229506,
    'Chalkhills and Children': 299866
}

empty_dict = {
    'Garden of Earthly Delights': 0,
    'The Mayor of Simpleton': 0,
    'King for a Day': 0,
    'Here Comes President Kill Again': 0,
    'The Loving': 0,
    'Poor Skeleton Steps Out': 0
}

test_array = [
    {
        'title': 'Garden of Earthly Delights',
        'score': 65,
        'weighted_score': 5.389465538958884
    },
    {
        'title': 'The Mayor of Simpleton',
        'score': 87,
        'weighted_score': 5.675185304835394
    },
    {
        'title': 'King for a Day',
        'score': 54,
        'weighted_score': 3.2256234849064
    },
    {
        'title': 'Here Comes President Kill Again',
        'score': 89,
        'weighted_score': 5.24053582834159
    },
    {
        'title': 'The Loving',
        'score': 76,
        'weighted_score': 5.233351061658127
    },
    {
        'title': 'Poor Skeleton Steps Out',
        'score': 89,
        'weighted_score': 5.069170333580215
    },
    {
        'title': 'One of the Millions',
        'score': 56,
        'weighted_score': 4.335314685985335
    },
    {
        'title': 'Scarecrow People',
        'score': 76,
        'weighted_score': 5.259465130686799
    },
    {
        'title': 'Merely a Man',
        'score': 87,
        'weighted_score': 4.93301488110651
    },
    {
        'title': 'Cynical Days',
        'score': 76,
        'weighted_score': 4.116318635264241
    },
    {
        'title': 'Across This Antheap',
        'score': 65,
        'weighted_score': 5.195437655345473
    },
    {
        'title': 'Hold Me My Daddy',
        'score': 76,
        'weighted_score': 4.745222052063186
    },
    {
        'title': 'Pink Thing',
        'score': 76,
        'weighted_score': 4.751344489299572
    },
    {
        'title': 'Miniature Sun',
        'score': 89,
        'weighted_score': 5.596898995404062
    },
    {
        'title': 'Chalkhills and Children',
        'score': 78,
        'weighted_score': 6.408925869023575
    }
]


# -- MAIN LOOP -- #
def score_loop(tracklist: dict, mecil_scale: bool = True, show_details: bool = True, incomplete_durations: bool = False):
    manual_mode = False
    if incomplete_durations:
        answer = input("Would you like to enter manual duration insertion? [y/n]: ")
        if answer.strip().lower() == "y":
            manual_mode = True
    
    if manual_mode:
        print(f"Entering durations manually (Foramt: [{RED}H{RESET}:{BLUE}M{RESET}:{GREEN}S{RESET}])")
        for index, (track, duration) in enumerate(tracklist.items()):
            timecode = input(f"[{index + 1}/{len(tracklist)}] {track} : ")
            tracklist[track] = convert_timecode_to_ms(timecode)
    
    print("Entering scores manually")
    
    if mecil_scale:
        print("Mecil Scale (1-10) On")
        
    tracks: list = []
    album_length_ms = get_album_length(tracklist)
    
    for index, (track, duration) in enumerate(tracklist.items()):
        song: dict = {}
        score = int(input(f"[{index + 1}/{len(tracklist)}] {track}: "))
        
        if not mecil_scale:
            if score < 0:
                score =  0
            if score > 100:
                score = 100
            if score == None:
                score = 0
            
        else:
            if score < 0:
                score =  0
            if score > 10:
                score = 10
            if score == None:
                score = 0
            
            score = score * 10

        weighted_score = (duration/album_length_ms) * score
        song["title"] = track
        song["score"] = score
        song["weighted_score"] = weighted_score
        tracks.append(song)
    
    if show_details:
        get_album_details(tracks)
    album_score = get_album_score(tracks)
    
    print("-------------------------------")
    
    if album_score > 50:
        print(f"Final Score: {GREEN}{album_score}{RESET}")
    else:
        print(f"Final Score: {RED}{album_score}{RESET}")


# -- HELPERS -- #
def get_album_length(tracklist: dict) -> int:
    album_length_ms: int = 0
    
    try:
        for duration in tracklist.values():
            album_length_ms += duration
        if album_length_ms == 0:
            raise ValueError("Album length cannot be 0")
    except ValueError as e:
        print(f"Error : {e}")
        sys.exit(1)
        
    return album_length_ms

def get_album_score(tracks: list[dict]) -> int:
    total_score: float = 0
    for track in tracks:
        total_score += track.get("weighted_score")
    total_score = int(total_score)
    return total_score

def get_album_details(tracks: list[dict]):
    for track in tracks:
        title = track.get("title")
        score = track.get("score")
        print(f"{title} : {BLUE}{score}{RESET}")

def convert_timecode_to_ms(timecode: str) -> int:
    timecode = timecode.strip().lower()
    split_timecode: list[str] = timecode.split(":", 2)
    
    hour = int(split_timecode[0])
    minute = int(split_timecode[1])
    second = int(split_timecode[2])
    
    hour = hour * 60 * 60
    minute = minute * 60
    
    total_time_s = hour + minute + second
    total_time_ms = total_time_s * 1000
    
    return(total_time_ms)
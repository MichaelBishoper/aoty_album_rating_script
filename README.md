# Setup 
```git
git clone https://github.com/MichaelBishoper/aoty_album_rating_script aoty_rating_script

cd aoty_rating_script

pip install requests
```
## Running the Script Normally
From the project root:
```
cd src
python script.py [ARTIST_NAME] [ALBUM_NAME]
```
**Note**: Use python3 for Linux
## Adding the script to PATH (Windows)
Locate your python interpreter:
```
where.exe python
```
Example output -> `C:\Users\Wally\AppData\Local\Programs\Python\Python313\python.exe`

### Step 1

Create a `.bat` file in the project directory, its name will be the command you type in the terminal.

![screenshot_1](./screenshots/img_1.png)

### Step 2

Inside the `.bat` file enter the following:
```bat
@echo off
"C:\Users\Wally\AppData\Local\Programs\Python\Python313\python.exe" "C:\Users\Wally\aoty_ratings_script\src\script.py" %*
```

### Step 3

Copy the **root** directory of the project, where the `.bat` file is housed.

Example output -> `C:\Users\Wally\aoty_ratings_script`

Open "Edit System Environment Variables"

![screenshot_2](./screenshots/img_2.png)

Click on environment variables, then locate **Path** and click `edit`.

Click on `New` and enter the path to your project root.

### Step 4

Verify that the `.bat` program can be identified:

![screenshot_3](./screenshots/img_3.png)

# Usage
```bash
[your_script_name] -h

usage: script.py [-h] [-m] [-d] artistname albumname

Quickly calculate AOTY album rating based on weighted mean

positional arguments:
  artistname        The name of the artist. Use "" quotes for spaces
  albumname         The name of the album. Use "" quotes for spaces

options:
  -h, --help        show this help message and exit
  -m, --mecilscale  Ratings follow a 0-10 scale
  -d, --details     Print all track scores after rating
```
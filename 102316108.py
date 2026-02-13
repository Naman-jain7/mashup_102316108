# python 102316108.py <singer> <videos> <duration> <output>
# python 102316108.py "Sharry Maan" 11 25 output.mp3

import os
import sys

import shutil
import yt_dlp
from pydub import AudioSegment

def download_video(singer, num_videos):
    os.makedirs('downloads',exist_ok=True)
    search = f'ytsearch{num_videos}:{singer}'

    ydl_opts = {
        'format':'bestaudio/best',
        'outtmpl':'downloads/%(id)s.%(ext)s',
        'quiet':True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([search])

def process_audio(duration, output_file):
    combine = AudioSegment.empty()

    for file in os.listdir('downloads'):
        file_path = os.path.join('downloads',file)

        try:
            audio = AudioSegment.from_file(file_path)
            trimmed = audio[:duration*1000]
            combine+=trimmed
        except Exception as e:
            print(f'error processing {file}: {e}')

    combine.export(output_file, format='mp3')


def check_input():
    if len(sys.argv)!=5:
        print('wrong use of script')
        sys.exit(1)

    singer=sys.argv[1]

    try:
        number=int(sys.argv[2])
        duration=int(sys.argv[3])
    except ValueError:
        print('number of videos and duration must be integers')
        sys.exit(1)

    if number<=10:
        print('number of videos must be greater than 10')
        sys.exit(1)

    if duration<=20:
        print('duration must be greater than 20')
        sys.exit(1)

    output = sys.argv[4]

    return singer, number, duration, output


singer, number, duration, output_file = check_input()

try:
    download_video(singer, number)
    process_audio(duration, output_file)
    print('output file created')
except Exception as e:
    print(f'error occured: {e}')
finally:
    shutil.rmtree('downloads',ignore_errors=True)
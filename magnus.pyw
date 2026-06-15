#!/usr/bin/env python3 

# magnus.pyw - organizes, reformats, edits and archives music files for echo snowsky friendly format.

import os, re, sys      
import shutil as sl     # file/folder renaming
import taglib as tl     # music file tagging 
import argparse as ap   # cli arg handling

import pprint

file_extensions = [".flac", ".mp3", ".m4au"]

def main():

    songs = []
    song_regex_string = r"(.*)\.(flac|mp3|m4au)"
    song_regex = re.compile(song_regex_string)

    if len(sys.argv) > 1:

        if sys.argv[1] == "list":
            ls_music(song_regex)

        elif sys.argv[1] == "reformat":
            songs = scan(song_regex)
            reformat(songs)

        elif sys.argv[1] == "verify":



# Main Functions :

# this is mostly just a test function
def ls_music(song_regex: Regex, path:str=os.getcwd()):
    """Searches and prints all music files in current directory and its sub-directories 
    based on regex parameter.

    Keyword arguments:
    song_regex  -- regex for searching
    path        -- path pertaining to directory to be searched (default os.getcwd())
    """

    os.chdir(path)

    for content_i in os.listdir(path):

        if os.path.isfile(content_i):
            match = song_regex.search(content_i)

            if match is not None:
                print(f"{match.group()}")

        else:
            ls_music(song_regex, os.path.join(path, content_i))



def scan(condition: Regex, path:str=os.getcwd()) -> list:
    """Searches and prints all music files in current directory and its sub-directories 
    based on regex parameter.

    Keyword arguments:
    condition   -- regex for searching
    path        -- path pertaining to directory to be searched (default os.getcwd())
    """

    songs = []

    os.chdir(path)

    for content_i in os.listdir(path):

        if os.path.isfile(content_i):
            match = condition.search(content_i)

            if match is not None:
                song_path = os.path.join(path, match.group())
                songs.append((tl.File(song_path), song_path))

        elif os.path.isdir(content_i):
            songs += scan(condition, os.path.join(path, content_i))

    # important to go back to parent folder again if multiple sub-folders  
    os.chdir("..") 
    return songs


def reformat(songs:list):
    """Searches for all music files that violate the format specified. This function
    assumes the following predetermined format: <number> - <song_name>.<ext>. 

    Keyword arguments:
    songs  -- list of File objects pertaining to the songs inside the directory. 
    """
    matches_reformatted = []

    # filtering
    for song, filepath in songs:
        song_format_string = r"^(\d+)\s-\s("            # Number and dash
        song_format_string += song.tags["TITLE"][0]     # Song Title
        song_format_string += r")\.(\w+)$"              # File extension
        song_format_regex = re.compile(song_format_string)

        filename = os.path.basename(filepath)
        match = song_format_regex.search(filename)

        if match is None:
            matches_reformatted.append((song, filepath))

        song_format_string = ""

    # renaming songs
    for song, filepath in matches_reformatted:

        song_title = song.tags["TITLE"][0]
        tracknumber = song.tags["TRACKNUMBER"][0]

        # tracknumber has different formats, adjust as needed
        if len(tracknumber) > 2:
            tracknumber = tracknumber.split("/")[0]

        ext = os.path.splitext(filepath)[1]

        formatted_filename = f"{tracknumber} - {song_title}{ext}"

        cwd = os.path.dirname(filepath)

        formatted_filepath = os.path.join(cwd, formatted_filename)

        os.chdir(cwd)

        sl.move(filepath, formatted_filepath)








main()

# Wordle painter

this tool turns a standard 5x6 wordle grid into a canvas for pixel art. it scans a wordlist to find a secret target word and a specific sequence of six guesses that, when played, "paint" an image using grey, yellow, and green blocks.

the default pattern is set to among us crewmate, but you can easily customize the grid in the code to draw whatever you want.

### getting started
1.  place your `slowa.txt` in the project directory.
2.  run the script:
    ```bash
    python main.py
    ```
3.  the program will show you the target pattern first so you know what it's looking for.
4.  it will then print out every valid combination found in this format:
    `[number]. TARGET_WORD (guess 1, guess 2, guess 3, guess 4, guess 5, guess 6)`

### customization
want to draw something else? look for the `pattern_grid` variable at the top of the script. 
* use `O` for green
* use `X` for yellow
* use `.` for grey

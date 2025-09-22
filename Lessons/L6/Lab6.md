For this lab, repeat the modBOF but exploit the program `labSubmission`. It is almost identical to modBOF but you will need to change some things.

Download link to the 6_lab_files

Submit your exploit line using python syntax below to print your buffer.

The file should be one line of text, fix the ??? by replacing the FIRST set of "?"'s with the appropriate number of 'A's and the second "?"'s with the shellcode to exploit the program. Call it exploit.out

./labSubmission $(python3 'print("A"\*???????+"?????????")')
Your exploit.out file should only contain the above line!

IMPORTANT NOTES

For this submission, you need to use the `labSubmission` file, not the prior files in this module.
Hint at what you should submit to Gradescope (what it is looking for) where someNumber you will calculate in the exploit by following the videos:
./labSubmission $(python3 'print("A"\*someNumber+"\x??\x??\x??\x???")')

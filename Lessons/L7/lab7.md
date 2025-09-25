# Lab 7 (extra credits)

For this lab submission, exploit Crossfire again except this time, use a new payload.

Your payload should be the linux/x86/exec payload. Use the --list-options to see what you need to set, and have your payload execute the command `cat /etc/passwd` when it runs. Don't forget to filter out your bad bytes and put it in a format (python) which you can use in your exploit script. You can use the working exploit at the end of the lab but update the payload. If you do use it, also don't forget to change the length of the padding if your new payload is larger or smaller than the one we do in the lab (which is 95 bytes).

You should output your entire crossfire stderr and stdout to a file. If the exploit is successful, Crossfire will execute the command you give it and then crash.

┌──(kali㉿kali)-[/usr/games/crossfire/bin]
└─$ ./crossfire 2>&1 | strings > ~/exploit.out 127 ⨯

┌──(kali㉿kali)-[/usr/games/crossfire/bin]
└─$
Submit your exploit.out file to gradescope

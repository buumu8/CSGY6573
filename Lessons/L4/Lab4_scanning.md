For lab credit in this module, please go back the Netcat lab (4.6.1 - Lab - Netcat) and repeat the 3rd challenge. This time, redirect everything to a file, ncat.out. Submit that file for credit.

Using specifically ncat, create an encrypted tunnel between your host machine and Kali. If needed,
install ncat (not nc, which should already exist) using `apt-get install ncat`.
Note that some output from Ncat usually shows up in stderr. This needs to be captured too. You can use 2>&1 after your filename to redirect stderr. Example:

$ ncat --some-switches 4567 > ncat.out 2>&1
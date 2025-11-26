Go back to the Windows Privilege Escalation lab. Rerun the Windows Exploit Suggester against the output of systeminfo, but this time redirect your output to a file wes.out. Submit that file. 

(kalikali)-[~/wesng]
$ python wes.py -e systeminfo.txt > wes.out



Note:
Link to Windows 10 build 1607 Virtualbox image

If Windows 10 shows that is expired, launch command prompt
as administrator within the Windows 10 VM and run the command below:

slmgr /ato

This will extend the license for 90 days.
https://drive.google.com/file/d/1N4qgmqKhZyC_S1dWblWe8AISFMNZr3ns/view?usp=drivesdk
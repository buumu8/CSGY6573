## Windows Command Shell
- type = cat
  - C:\> type [file1] [file2] [*.*]
  - C:\> type [file] | more
  - C:\> type [file] | find /i "STRING"
  - C:\> type [file] | findsrt [regex]
- set [name] to view variables or leave blank to see all
  - C:\> set User
  - C:\> set system
- dir %systemroot%
### the net command is about users and local groups
- to list local users, like /etc/passwd
  - C:\> net user
- to list local groups
  - C:\> net localgroup
  - C:\> net localgroup administrators
- to list members of that group, ex. Administrators
  - C:\> net localgroup [group]
- to add a user
  - C:\> net user [name] [pass] /add
- to add an existing user to that group
  - C:\> net localgroup [group] [name] /add
  - /del to delete a user from a group or entirely
### SMB sessions
- to set up a new SMB session with a target [IP/name]
  - C:\> net use \\[target] [pass] /u:[user]
- to end a session or all sessions
  - C:\> net use \\[target] /del
  - C:\> net use * /del
- Mount a fileshare
  - C:\> net use * \\[target]\[share] [pass] /u:[user]
  - Automatically uses next drive letter starting from Z
  ### The netsh command lets you interact with Windows networking including firewall
  - Interactive Shell
    - C:\> netsh
  - List commands
    - C:\> netsh /?
  - To see the firewall configuration
    - C:\> netsh advfirewall show allprofiles
  - To see how to add or delete firewall rules
    - C:\> netsh advfirewall [add/del] rule
    - C:\> netsh advfirewall firewall add rule ?
    - C:\> netsh advfirewall [add/del]
           rule name="[name]"
           dir=[in/out]
           action=[allow/block/bypass]
           localip=['any' /address/subnet/range/list]
           remoteip=['any' /address/subnet/range/list/'localsubnet' /more..]
           and more options like localport,remoteport, protocol,interface...
### reg commands 
- to look up a registry key
  - C:\> reg query [KeyName]
- To add a key
  - C:\> reg add [KeyName] / [ValueName] /t [type] /d [Data]
- Export setting to a file
  - C:\> reg export [keyName] [filename.reg]
- See all options
  - C:\> reg /?
- Works remotely to with an administrative SMB session
  - C:\> reg query \\[hostname]\[KeyName]
### the service control command
- Query running services
  - C:\> sc query
- Query service by state
  - C:\> sc query state=[active/inactive/all]
- Get info on a service
  - C:\> sc qc [name]
- Start or stop
  - C:\> sc [start/stop] [name]
### Windows Management Instrumentation Framework
- Get the service name from querying all, using Services.msc, or
  - C:\> wmic service where (displayname like "%[search_string]%") get name
  
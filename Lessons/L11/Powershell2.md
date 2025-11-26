# Powershell
- object-oriented
## in Kali
- sudo apt-get install powershell
- pwsh
## Basics
- PS C:\> help [command] -detailed -examples
- PS C:\> get-command [search]
- PS C:\> get-command Start-*
- Set-
- Get- 
- New-
- Read-
- Find-
- Start-
- Enable-
- Add-
## Commandlets
- ls,dir = Get-ChildItem 
- cp,copy = Copy-Item
- mv,move = Move-Item
- grep,find,sls = Select-String
- man,help = Get-Help
- cat,type = Get-Content
- ps,tasklist = Get-Process
- pwd,cd = Get-Location
- PS C:\> Get-Alias -Definition [cmdlet]
## 
- PS C:\> ls | gm (get-member)
- PS C:\> ls | fl (format-list)
- PS C:\> 1..10
- PS C:\> 1..10 | % {echo $_*2}
- PS C:\> 1..10 | % {$_*2}
- PS C:\> alias ?
- PS C:\> Get-Alias -Definition Where-Object
- PS C:\> Get-Service | ? {$_.DisplayName -like "*xbox*"}
- PS C:\> Get-Service | ? {$_.DisplayName -like "*xbox*"} | select DisplayName,Status | fl
- PS C:\> ls -r [dir] [file] | % {echo $_.fullname}
- PS C:\> ls -r \ "*putty*" 2>$null | % {echo $_.FullName}
- PS C:\> ls -r \ "hosts" 2>$null | % {gc $_.FullName} | sls 127.0.0.1
- PS C:\> 1..10 | % {gc .\hello.txt}
- PS C:\> 1..10 | % {$preface; gc .\hello.txt}
- PS C:\> $target = "45.33.32.156"
- PS C:\> 1..100 | % {echo ((new-object Net.Sockets.TcpClient).Connect($target,$_)) "$_ open"} 2>$null
- 
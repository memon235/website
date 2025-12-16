Set oShell = CreateObject ("Wscript.Shell") 
Dim strArgs
strArgs = "cmd /c mongo.bat"
oShell.Run strArgs, 0, false
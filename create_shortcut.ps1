$WshShell = New-Object -comObject WScript.Shell
$desktop = [Environment]::GetFolderPath('Desktop')
$Shortcut = $WshShell.CreateShortcut("$desktop\Key保险箱.lnk")
$Shortcut.TargetPath = 'C:\Users\86158\key-safe\dist\KeySafe.exe'
$Shortcut.WorkingDirectory = 'C:\Users\86158\key-safe\dist'
$Shortcut.Description = 'Key 保险箱 - 账号备忘录'
$Shortcut.Save()
Write-Output "Shortcut created at: $desktop\Key保险箱.lnk"

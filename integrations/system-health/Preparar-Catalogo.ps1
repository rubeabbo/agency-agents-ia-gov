# Windows PowerShell 5.1+ / PowerShell 7. No requiere administrador.
$ErrorActionPreference = 'Stop'
$state = Join-Path $env:APPDATA 'com.zerologic.agency-agents-app\state\catalog.json'
$src = (Get-Content -Raw -Encoding UTF8 -LiteralPath $state | ConvertFrom-Json).path
$src = (Resolve-Path -LiteralPath $src).Path.TrimEnd('\')
$root = Join-Path $HOME ('IA-Gov-Mantenimiento-' + [guid]::NewGuid().ToString('N').Substring(0,8))
$dest = Join-Path $root 'Catalogo'
if ($root.StartsWith($src + '\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Destino dentro del origen' }
if (Test-Path -LiteralPath "$src\system-health") { throw 'La carpeta system-health ya existe. Revisar antes de continuar.' }
$entries = @(Get-ChildItem -LiteralPath $src -Recurse -Force)
if ($entries | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint }) { throw 'Revisar enlaces del catalogo' }
$old = @(Get-ChildItem -Path "$src\*\*.md" -File)
if (!$old.Count) { throw 'Catalogo sin perfiles' }
New-Item -ItemType Directory -Path $root | Out-Null
Copy-Item -LiteralPath $src -Destination $dest -Recurse -Force
$p = Join-Path $dest 'divisions.json'
$v = Get-Content -Raw -Encoding UTF8 -LiteralPath $p | ConvertFrom-Json
$v.divisions | Add-Member -NotePropertyName 'system-health' -NotePropertyValue ([pscustomobject]@{label='Salud y mantenimiento de equipos';icon='Activity';color='#0F766E'})
[IO.File]::WriteAllText($p,($v | ConvertTo-Json -Depth 40),[Text.UTF8Encoding]::new($false))
New-Item -ItemType Directory -Path "$dest\system-health" | Out-Null
$profiles = @(
  'system-health/diagnostico-de-equipo.md'
  'system-health/analista-de-rendimiento.md'
  'system-health/planificador-de-mantenimiento.md'
  'system-health/ejecutor-de-mantenimiento.md'
  'system-health/auditor-de-estabilidad.md'
)
foreach ($rel in $profiles) {
  $out = Join-Path $dest $rel
  Invoke-WebRequest -UseBasicParsing -Uri "https://raw.githubusercontent.com/rubeabbo/agency-agents-ia-gov/92cc7a6a251b40cf0e7b1ae8dd90c61431c8f3f0/$rel" -OutFile $out
  if ((Get-Content -Raw -Encoding UTF8 -LiteralPath $out) -notmatch '^---\r?\nname: ') { throw "Perfil invalido $rel" }
}
foreach ($file in $old) {
  $other = $dest + $file.FullName.Substring($src.Length)
  if ((Get-FileHash -LiteralPath $file.FullName).Hash -ne (Get-FileHash -LiteralPath $other).Hash) { throw "Diferencia en $other" }
}
$total = @(Get-ChildItem -Path "$dest\*\*.md" -File).Count
if ($total -ne ($old.Count + 5)) { throw 'Conteo incorrecto' }
Write-Host "Catalogo verificado con $total perfiles. Seleccionar en Agency Agents: $dest"
Add-Type -AssemblyName System.IO.Compression.FileSystem
$versions = @{
  'brenordv/mcp-os-doctor' = 'a53d631c5096aee81398ebec2ce6356ca6590787'
  'crrristang726/windows-c-drive-cleanup-skill' = 'd20848191c8a66af6cc502d7b0898d125a4585c4'
  'bleachbit/bleachbit' = 'e9c48cf4f120f3dccf0c70784197a5d7286707c8'
  'laaielichter/Agentdisk' = '2a004098eb8d47cf8eed27184b405970d2392c1c'
  'Nongfsq/win11-storage-governance-kit' = '32216f480688cca85a4f7d5b955783493240af49'
}
foreach ($project in $versions.Keys) {
  $sha = $versions[$project]
  $name = $project.Split('/')[1]
  $zip = Join-Path $root "$name.zip"
  try {
    Invoke-WebRequest -UseBasicParsing -Uri "https://github.com/$project/archive/$sha.zip" -OutFile "$zip.part"
    $archive = [IO.Compression.ZipFile]::OpenRead("$zip.part")
    try {
      if (!$archive.Entries.Count -or ($archive.Entries | Where-Object { !$_.FullName.StartsWith("$name-$sha/",[StringComparison]::OrdinalIgnoreCase) })) { throw 'Estructura ZIP inesperada' }
    } finally { $archive.Dispose() }
    Rename-Item -LiteralPath "$zip.part" -NewName "$name.zip"
    Get-FileHash -LiteralPath $zip -Algorithm SHA256
  } catch { Write-Warning "$project pendiente. $_" }
}
Write-Host "Carpeta de entrega: $root"

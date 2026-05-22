from pathlib import Path
import zipfile

root = Path(__file__).parent
vsix = root / 'cyanox-syntax-0.0.1.vsix'
with zipfile.ZipFile(vsix, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', '''<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="json" ContentType="application/json"/>
  <Default Extension="md" ContentType="text/markdown"/>
  <Default Extension="xml" ContentType="application/xml"/>
</Types>
''')
    z.writestr('extension.vsixmanifest', '''<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Id="cyanox-syntax" Version="0.0.1" Publisher="cyanox"/>
    <DisplayName>Cyanox Syntax</DisplayName>
    <Description>Syntax highlighting for Cyanox .cn files with custom colors.</Description>
    <GalleryFlags>Public</GalleryFlags>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code" Version="[1.80.0, )"/>
  </Installation>
  <Dependencies/>
</PackageManifest>
''')
    for p in root.rglob('*'):
        if p.is_file() and p.name != vsix.name:
            rel = p.relative_to(root)
            z.write(p, 'extension/' + str(rel).replace('\\', '/'))
print('created', vsix)

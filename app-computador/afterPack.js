// Põe o ícone e o nome da Escola Feliz no .exe do Windows (sem precisar de Wine)
const fs = require('fs'), path = require('path');
exports.default = async function (ctx) {
  if (ctx.electronPlatformName !== 'win32') return;
  const ResEdit = require('resedit');
  const exe = path.join(ctx.appOutDir, ctx.packager.appInfo.productFilename + '.exe');
  const data = fs.readFileSync(exe);
  const nt = ResEdit.NtExecutable.from(data, { ignoreCert: true });
  const r = ResEdit.NtExecutableResource.from(nt);
  const ico = ResEdit.Data.IconFile.from(fs.readFileSync(path.join(__dirname, 'build', 'icon.ico')));
  ResEdit.Resource.IconGroupEntry.replaceIconsForResource(r.entries, 1, 1033, ico.icons.map(i => i.data));
  const vi = ResEdit.Resource.VersionInfo.fromEntries(r.entries)[0];
  if (vi) {
    vi.setStringValues({ lang: 1033, codepage: 1200 }, { ProductName: 'Escola Feliz', FileDescription: 'Escola Feliz', CompanyName: 'Escola Feliz', OriginalFilename: 'Escola Feliz.exe', InternalName: 'Escola Feliz', LegalCopyright: 'Escola Feliz', FileVersion: '1.4.2', ProductVersion: '1.4.2' }); vi.setFileVersion(1,4,2,0); vi.setProductVersion(1,4,2,0);
    vi.outputToResourceEntries(r.entries);
  }
  r.outputResource(nt);
  fs.writeFileSync(exe, Buffer.from(nt.generate()));
};

// Kontrollerar färjelistan i prototyp/index.html: att inga linjer gömts i kommentarer,
// att alla hamnar har koordinater och att alla rederier och hamnbussar finns.
const fs = require("fs");
const src = fs.readFileSync(process.argv[2] || "prototyp/index.html", "utf8");
const grab = (re, what) => { const m = re.exec(src); if(!m){ console.error("Hittar inte " + what); process.exit(1); } return m[1]; };
const body = grab(/const FERRIES = (\[[\s\S]*?\n\]);/, "FERRIES");
const F = eval(body), P = eval("(" + grab(/const PORTS = (\{[\s\S]*?\});/, "PORTS") + ")");
const ops = grab(/const FERRY_OPS = (\{[\s\S]*?\n\});/, "FERRY_OPS");
const A = eval("(" + grab(/const PORT_ACCESS = (\{[\s\S]*?\});/, "PORT_ACCESS") + ")");
const fel = [];
const iText = (body.match(/\["[^"]+","[^"]+",\[/g) || []).length;
if(iText !== F.length) fel.push(`${iText} linjer i texten men ${F.length} i listan (gömd i kommentar eller dubbelt komma?)`);
F.forEach((f, i) => {
  if(!f) return fel.push(`tom plats i listan efter ${F[i-1]}`);
  for(const p of [f[0], f[1]]) if(!P[p]) fel.push(`hamnen ${p} saknar koordinater`);
  for(const k of f[2]) if(!ops.includes("\n  " + k + ":")) fel.push(`rederiet ${k} finns inte (${f[0]}–${f[1]})`);
});
for(const p in A) if(!P[p]) fel.push(`PORT_ACCESS har ${p} som inte finns bland hamnarna`);
if(fel.length){ console.error(fel.join("\n")); process.exit(1); }
console.log(`${F.length} färjelinjer, ${Object.keys(P).length} hamnar, ${Object.keys(A).length} hamnbussar: ok`);

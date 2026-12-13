// Kontrollerar översättningarna i prototyp/lang/: samma nycklar som svenskan, samma platshållare,
// och pluralformer som Intl.PluralRules behöver för språket.  Kör:  node kolla_sprak.js ../prototyp/lang
const fs = require("fs"), path = require("path");
const dir = process.argv[2];
global.window = {};
for (const f of fs.readdirSync(dir).filter(f => f.endsWith(".js"))) eval(fs.readFileSync(path.join(dir, f), "utf8"));
const I = window.I18N, sv = I.sv;
const ph = s => (typeof s === "object" ? Object.values(s).join(" ") : s).match(/\{\w+\}/g)?.sort().filter((x,i,a)=>a.indexOf(x)===i).join(",") || "";
let bad = 0;
for (const [l, d] of Object.entries(I)) {
  const pr = new Intl.PluralRules(l === "nb" ? "nb" : l);
  const cats = pr.resolvedOptions().pluralCategories.filter(c => !(c === "many" && ["fr","es","it","pt","ca"].includes(l)));
  const miss = Object.keys(sv).filter(k => !(k in d)), extra = Object.keys(d).filter(k => !(k in sv));
  const phBad = Object.keys(sv).filter(k => k in d && ph(sv[k]).split(",").filter(x=>x && x!=="{n}").some(x => !ph(d[k]).includes(x)));
  const plBad = Object.keys(sv).filter(k => typeof sv[k] === "object" && k in d).filter(k => typeof d[k] !== "object" || cats.some(c => c !== "other" && !(c in d[k]) && !(c==="many" && ["cs","sk","lt"].includes(l))));
  const n = miss.length + extra.length + phBad.length + plBad.length; bad += n;
  console.log(l.padEnd(3), Object.keys(d).length, n ? `SAKNAS:${miss} EXTRA:${extra} PLATSHÅLLARE:${phBad} PLURAL:${plBad}` : "ok");
}
process.exit(bad ? 1 : 0);

// Compiles src/packs/<pack>/*.json into LevelDB packs under packs/<pack>.
import { compilePack } from "@foundryvtt/foundryvtt-cli";
import fs from "node:fs";
const [src = "src/packs", dest = "packs"] = process.argv.slice(2);
for (const p of fs.readdirSync(src)) {
  fs.rmSync(`${dest}/${p}`, { recursive: true, force: true });
  await compilePack(`${src}/${p}`, `${dest}/${p}`, { log: false, recursive: false });
  console.log("compiled", p);
}

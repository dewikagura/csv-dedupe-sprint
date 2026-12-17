"""Write the CSV dedupe Node program entry to /output/entry.txt."""

import os

ENTRY = """import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
mkdirSync('/output',{recursive:true});
for (const name of readdirSync('/input').filter(n=>n.endsWith('.in'))) {
  const lines=readFileSync('/input/'+name,'utf8').split('\\n');
  if (lines.at(-1)==='') lines.pop();
  const seen=new Set(), out=lines.length?[lines[0]]:[];
  for (let i=1;i<lines.length;i++)
    if (!seen.has(lines[i])) {seen.add(lines[i]);out.push(lines[i]);}
  writeFileSync('/output/'+name.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
}
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()

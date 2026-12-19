// TTF -> MapLibre glyph ranges for the Oil & Water chart. Font: Inter (SIL OFL), by Rasmus Andersson; static cuts made from the variable font.
const fontnik=require('/home/claude/glyphs/node_modules/fontnik'),fs=require('fs'),path=require('path');
const D='/home/claude/google/fonts/ofl/inter/',F=[['Inter Light','Inter-Light.ttf'],['Inter Regular','Inter-Regular.ttf'],['Inter SemiBold','Inter-SemiBold.ttf']];
const R=[[0,255],[256,511],[8192,8447]];
(async()=>{for(const[n,f]of F){const d=path.join('/home/claude/blueblaze/app/glyphs',n);fs.mkdirSync(d,{recursive:true});const b=fs.readFileSync(D+f);
 for(const[a,z]of R)await new Promise((ok,no)=>fontnik.range({font:b,start:a,end:z},(e,r)=>{if(e)return no(e);fs.writeFileSync(path.join(d,`${a}-${z}.pbf`),r);ok()}));console.log(n,'done')}})();

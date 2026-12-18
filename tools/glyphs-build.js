// TTF -> MapLibre glyph ranges. Fonts: IM Fell English (SIL OFL), by Igino Marini.
const fontnik=require('fontnik'),fs=require('fs'),path=require('path');
const F=[['IM Fell English SC','/home/claude/google/fonts/ofl/imfellenglishsc/IMFeENsc28P.ttf'],['IM Fell English','/home/claude/google/fonts/ofl/imfellenglish/IMFeENrm28P.ttf'],['IM Fell English Italic','/home/claude/google/fonts/ofl/imfellenglish/IMFeENit28P.ttf']];
const R=[[0,255],[256,511],[8192,8447]];
(async()=>{for(const[n,f]of F){const d=path.join('/home/claude/blueblaze/app/glyphs',n);fs.mkdirSync(d,{recursive:true});const b=fs.readFileSync(f);
 for(const[a,z]of R)await new Promise((ok,no)=>fontnik.range({font:b,start:a,end:z},(e,r)=>{if(e)return no(e);fs.writeFileSync(path.join(d,`${a}-${z}.pbf`),r);ok()}));console.log(n,'done')}})();

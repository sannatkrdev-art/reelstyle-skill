// Content for engine/depth3d.html. Every time here comes from words.json ("perspective" re-timed to 3.49 from the first pass; the hinted pass put it on top of "sab").
window.SCENE={
  palette:'graphite',          // graphite | emerald | cream | blue  (engine/palettes.js)
  keepBackground:true,          // his real room stays; the mask is only used to put 3D things behind him
  ribbon:[7.20,9.40],           // glass ribbon: one orbit, behind his head first, front pass about 8.3
  clap:[8.05,8.78,8.50],        // glass clapperboard on "director" (in, out, snap time); gone before VISION rises
  frames:300, seconds:10,
  // shot times: split = slab breaks into cards, room = he steps out of the card into the room
  split:3.70, room:6.70,
  word:'VISION', wordAt:8.98,  // the 3D word behind his head, lands on "vision"
  // captions: [start, text]; *word* = accent. Empty text = no caption (the 3D word is on screen)
  caps:[[0.00,'Isme'],[0.42,'*scratch* se'],[1.04,'likha hua'],[1.38,'hai.'],[1.62,'Aur sirf'],[2.06,'*detailings*'],[2.40,'nahi bhai.'],
        [2.78,'*Camera*'],[3.08,'*angle,*'],[3.49,'*perspective*'],[3.94,'sab kuch'],[4.32,'ek *director*'],[4.84,'ke tarah'],[5.12,'sochta hai'],
        [5.54,'yeh *tool.*'],[6.12,'Aur yeh'],[6.48,'tool bhai'],[6.74,'*maine*'],[7.02,'banaya hai.'],[7.34,'Isme'],[7.56,'*detailings*'],
        [8.00,'ke saath'],[8.32,'ek *director*'],[8.86,''],[9.24,'bhi milega'],[9.68,'tumhe.']],
  events:[[0.45,'swipe'],[3.72,'swipe'],[6.72,'swipe'],[8.20,'swipe'],[8.50,'click'],[8.98,'impact']]
};

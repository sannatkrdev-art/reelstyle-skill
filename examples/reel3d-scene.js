// Example content for engine/reel3d.html: a 15-second reel that uses most elements. Copy to <project>/scene.js and replace
// every time with real times from words.json, and every caption with what the speaker really says.
// Pixels are in the 1080x1920 frame. z is depth: 0.9 = the speaker's cut-out layer; below 0.9 is behind him, above is in front.
// Full field list: references/reel3d.md
window.SCENE={
  palette:'graphite', frames:450, seconds:15,
  head:[540,860],                  // centre of the speaker's head in the frame (px)
  // camera keys: [time, distance ('F' = full frame), yaw, pitch, look-at x, look-at y]
  cam:[[0,5.6,.14,.03],[1.2,'F'],[5.4,'F'],[6.0,6.8,-.20,.06,0,.25],[7.0,'F'],[11.3,'F'],
       [11.9,8.4,.22,.08,0,.35],[12.6,'F'],[14.2,'F'],[15,4.45]],
  // where the video sits: [time, centre x, centre y, width, height, roundness 0..1]; 'F' = full frame
  layout:[[0,'F'],[3.5,'F'],[3.9,540,640,900,675,0],[5.3,540,640,900,675,0],[5.7,'F'],
          [10.5,'F'],[10.9,540,700,620,620,1],[11.6,540,700,620,620,1],[12.0,'F'],[15,'F']],
  // the flyer: a picture with wings that flies off. No img here, so the grey stand-in card shows.
  // To use a picture, the user must supply one they have the right to use (their own photo or artwork),
  // save it in the project (e.g. assets/pic.png) and add img:'assets/pic.png'. Never download someone else's photo.
  flyer:{label:'YOUR PIC',in:.10,fly:1.30,x:540,y:1000,h:900,z:1.3,rays:.8},
  chips:[{in:.90,out:1.70,x:220,y:1180,z:.9,w:360,h:150,ry:.35,rz:-.05,label:'HOOK'}],
  words:[{t:'HOW',in:2.00,out:2.30,fast:true,h:250,col:'chrome'},
         {t:'WHY',in:2.32,out:2.70,fast:true,h:250,col:'gold'},
         {t:'NOW',in:2.72,out:3.30,fast:true,h:250,punch:true},
         {t:'BEFORE',in:4.00,fall:4.80,out:5.30,z:.5,y:1170,h:200,w:800,col:'red',ry:.1},
         {t:'IDEA',in:6.40,out:7.00,h:270,punch:true},
         {t:'DONE',in:13.70,out:99,h:280,punch:true}],
  orbit:{cx:-.10,cy:.18,dy:.66,rx:.74,rz:.62,w:2.5},     // ring that a0 cards and gems revolve on
  cards:[{in:7.20,out:8.60,a0:2.2,w:300,h:220,art:'chart'},
         {in:7.20,out:8.60,a0:4.3,w:290,h:210,art:'wave'},
         {in:7.20,out:8.60,a0:6.4,w:270,h:190,art:'swatch'},
         {in:13.70,out:14.90,x:170,y:1120,z:.6,w:240,h:170,ry:.4,label:'STEP 1'}],
  gems:[{in:7.60,out:8.60,a0:1.1,size:150,shape:'torus'},
        {in:7.60,out:8.60,a0:3.2,size:170,shape:'ico',tint:[1,.93,.8]},
        {in:13.70,out:14.90,x:900,y:1150,z:1.2,size:120,shape:'pill'}],
  mask:[8.70,9.30],                                       // blur the room, glowing outline scan
  ribbon:{t:[9.20,10.50],cx:-.10,cy:-.135,dy:.455,rx:.56,rz:.55,hw:.15},
  eq:[10.90,11.60], eqAt:[110,1340,40,330],
  styles:{in:11.70,out:12.30,n:11,frames:108,names:['Style 1','Style 2','Style 3','Style 4','Style 5','Style 6','Style 7','Style 8','Style 9','Style 10','Style 11']},
  slash:13.05,
  comment:{in:13.20,text:'YES',keys:[13.40,13.52,13.64],send:14.10},
  // the pet (the skill's own character): t = arrival time, d = travel time before it, p = [x px, y px, z], px = height in px
  pet:[{t:5.90,d:.40,p:[880,1150,1.25],px:178,act:'wave',ry:-.3},
       {t:6.40,act:'power'},
       {t:7.10,act:'idle'},
       {t:7.60,act:'cheer'},{t:8.60,act:'idle'},
       {t:10.95,d:.40,p:[850,1290,1.25],px:190,act:'point',ry:-.5},
       {t:11.80,d:.22,px:0},
       {t:12.95,d:.40,p:[255,1182,1.6],px:150,act:'type',ry:.25},
       {t:14.20,act:'kick',ry:.25}],
  // captions: [start, text]; *word* = accent. Empty text = no caption (a 3D word or the comment box carries it)
  caps:[[0.00,'This is the *hook*'],[1.80,''],[3.40,'Line *two*'],[4.00,'the *old* way'],[5.40,'Line three'],[6.40,''],
        [7.10,'*Cards* fly around'],[8.70,'*Masking*'],[9.30,'*Ribbon* pass'],[10.60,'*Sound* bars'],[11.80,'*Many* styles'],
        [13.10,''],[14.30,'Last *line*']],
  // sounds: [time, name] or [time, name, volume 0..1]. Built in: click pop select correct swipe impact.
  // With SFXDIR=<folder>, <folder>/<name>.wav|mp3 is used instead (the user's own licensed sounds).
  events:[[0.05,'swipe',.5],[1.30,'swipe'],[2.00,'pop'],[2.32,'pop'],[2.72,'impact',.5],[3.90,'swipe'],[4.80,'impact',.3],
          [6.00,'swipe'],[6.40,'impact'],[7.20,'select'],[8.70,'click'],[9.20,'swipe',.4],[11.80,'swipe'],[13.05,'swipe',.6],
          [13.40,'click'],[13.52,'click'],[13.64,'click'],[14.10,'correct'],[13.70,'impact',.5]]
};

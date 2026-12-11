import json
S="3D animated movie style, stylized cartoon character with big expressive eyes, smooth simplified skin, soft rounded features, high quality CGI animation, cinematic lighting."
ME="Manish, a young South Asian man with messy short black hair, a thin black mustache and a small chin beard, as a single 3D cartoon character, wearing a yellow hard hat on his head with a small headlamp on its front, and an orange hi-vis vest over a white T-shirt. He is alone"
SITE="a cartoon construction site"
NOSPEAK=" He does not speak; only ambient sound."
shots=[
 ("s01_site",0,"Wide establishing shot of "+SITE+" at night under a big full moon, dark blue night sky with stars. The site is messy: scattered wooden planks, an open square hole in the ground, a fallen yellow guardrail, a ladder leaning loose against a wall, tangled cords. The camera slowly pushes in. Crickets chirp. No people.",121,""),
 ("s02_phone",0,"Close-up of a smartphone lying on a wooden desk in a dark site office at night. The phone screen lights up and buzzes with a new message notification that reads INSPECTION 7 AM TOMORROW. A wall clock behind shows 11 o'clock. Buzzing sound. No people.",97,""),
 ("s03_shock",1,ME+", stands on "+SITE+" at night, lit by moonlight and his headlamp, framed from the waist up. He reads his phone, his face drops in shock, then he looks up at the messy site around him with wide eyes. He says \"Seven AM?!\"",97,"Seven AM?!"),
 ("s04_ready",1,ME+", stands on "+SITE+" at night, framed from the waist up. He rolls up his sleeves, clicks on his headlamp so a bright beam shines out, tightens his hard hat and nods with determination."+NOSPEAK,121,""),
 ("s05_ladder",1,"Medium wide shot. "+ME+", on "+SITE+" at night, lit by floodlights. He ties the top of a tall ladder to the wall with a rope, tugs it twice to test it, then gives a thumbs up."+NOSPEAK,145,""),
 ("s06_planks",1,"Medium wide shot. "+ME+", on "+SITE+" at night under floodlights. He carries long wooden planks and stacks them neatly on a pallet, then wipes the sweat from his forehead."+NOSPEAK,145,""),
 ("s07_rain",1,"Medium wide shot. "+ME+", on "+SITE+" at night in sudden heavy rain, lightning flashes in the sky, thunder rumbles. Soaking wet, he quickly pulls a blue tarp over a stack of materials and holds it down."+NOSPEAK,145,""),
 ("s08_dark",1,ME+", on "+SITE+" at night. The floodlights flicker and go completely dark. Pitch black, only the beam of his headlamp lights the scene. He freezes, looks around nervously, framed from the waist up."+NOSPEAK,121,""),
 ("s09_edge",1,"Low angle shot near the ground in the dark at night on "+SITE+". Only the beam of a headlamp lights the scene. "+ME+" walks slowly toward the camera, the headlamp beam sweeping the ground, and stops suddenly with his boot right at the edge of an open square hole in the ground. He gasps and freezes."+NOSPEAK,145,""),
 ("s10_cover",1,"Medium wide shot. "+ME+", on "+SITE+" at night, lit by his headlamp. He drags a big plywood sheet over an open hole in the ground, then sprays the word HOLE on it with orange spray paint."+NOSPEAK,145,""),
 ("s11_rail",1,"Medium wide shot. "+ME+", on the edge of a building floor on "+SITE+" at night under floodlights. He lifts a fallen yellow guardrail upright, bolts it in place with a wrench, then shakes it hard to check it is solid."+NOSPEAK,145,""),
 ("s12_car",0,"Wide shot of the gate of "+SITE+" at dawn, pink and orange sky. A small white car pulls up to the gate, its headlights shining. Engine sound, then the engine stops. No people visible.",97,""),
 ("s13_rush",1,"Medium wide shot. "+ME+", on "+SITE+" at dawn. He sprints to a loose ladder by the gate and ties it to the wall with a rope as fast as he can, panting, then turns around."+NOSPEAK,121,""),
 ("s14_inspector",0,"Medium shot on "+SITE+" in the morning sun. A 3D cartoon woman inspector with a dark bun, round glasses and a white hard hat walks slowly holding a clipboard, looking around carefully with a stern frown, writing on the clipboard. Footsteps, otherwise silence.",121,""),
 ("s15_sweat",1,ME+", stands stiffly on "+SITE+" in the morning sun, framed from the chest up. He is sweating nervously, holds his breath, eyes darting to the side, a drop of sweat runs down his face."+NOSPEAK,97,""),
 ("s16_passed",0,"Close-up of a clipboard checklist on "+SITE+" in the morning sun. A hand with a green pen ticks the boxes one by one, then a big red stamp comes down and stamps PASSED on the page. Stamp thud. No faces visible.",97,""),
 ("s17_sleep",1,"Medium wide shot. "+ME+", on "+SITE+" in the morning sun. He lets out a huge sigh of relief and smiles, then flops backward onto a stack of wooden pallets, tips his hard hat over his eyes and falls asleep, snoring loudly.",145,""),
]
NEG="photorealistic, real photo, live action, realistic skin, skin pores, camera footage, webcam, film grain, blurry, low quality, deformed face, text artifacts"
D=json.load(open("web/script/configs2.json",encoding="utf-8"))[0]
D=dict(D); D["cfg"]=3; D["negative"]=NEG
out=[D]; plan=[]
for k,l,p,fr,line in shots:
    p=S+" "+p
    plan.append({"key":k,"lora":l,"line":line,"frames":fr})
    for s in ((42,7,123) if l else (42,7)):
        c={"name":f"{k}_s{s}","seed":s,"frames":fr,"width":1024,"height":576,"prompt":p,"lora_strength":1.0 if l else 0.0}
        if s==123: c["sampler"]="euler"
        out.append(c)
json.dump(plan,open("v10/script/shots.json","w",encoding="utf-8"),indent=1)
test=[out[0]]+[c for c in out[1:] if c["name"].startswith("s08_")]
rest=[out[0]]+[c for c in out[1:] if not c["name"].startswith("s08_")]
json.dump(test,open("v10/script/cfg_test.json","w",encoding="utf-8"),indent=1)
json.dump(rest,open("v10/script/cfg_all.json","w",encoding="utf-8"),indent=1)
print(len(out)-1)

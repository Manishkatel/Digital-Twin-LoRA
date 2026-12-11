import json
S="3D animated movie style for kids, stylized cartoon character with big expressive eyes, smooth simplified skin, soft rounded features, bright saturated colors, high quality CGI animation, comedy cartoon."
P="3D animated movie style for kids, bright saturated colors, high quality CGI animation, comedy cartoon."
ME="Manish, a young South Asian man with messy short black hair, a thin black mustache and a small chin beard, as a single 3D cartoon character, wearing a yellow hard hat on his head and an orange hi-vis vest over a white T-shirt. He is the only person"
SITE="a bright colorful toy-like cartoon construction site on a sunny morning"
VO="Comedy cartoon. He has a squeaky little baby boy voice, babbling and silly like a toddler boy in a funny kids' cartoon."
NS=" He does not speak."
shots=[
 ("k01_title",0,P+" Wide shot of "+SITE+", colorful toy bricks, a little crane and a cement mixer. A cartoon rooster stands on a stack of bricks and crows loudly. No people.",97,""),
 ("k02_hello",1,S+" "+ME+". He skips happily onto "+SITE+" and waves at the camera with a huge grin, framed from the waist up. "+VO,121,"Good morning, friends! Time to build!"),
 ("k03_sign",0,P+" Close-up of a big blank white wooden sign with a bright red border standing at the gate of "+SITE+". The sign is empty with no text. No people.",73,""),
 ("k04_panic",1,S+" "+ME+", standing at the gate of "+SITE+", framed from the waist up. He reads a sign, gasps with a big shocked face, and pats his pockets in panic. "+VO,121,"Uh-oh! Where is my helmet?"),
 ("k05_duck",1,S+" "+ME+", on "+SITE+", framed from the waist up. He looks inside a blue bucket and pulls out a yellow rubber duck, it squeaks, he holds it up to the camera with a silly face. "+VO,121,"Nope. That's a duck!"),
 ("k06_puppy",1,S+" "+ME+", kneeling on "+SITE+", framed from the waist up. He lifts the ear of a sleeping fluffy brown puppy to peek under it; the puppy wakes up and licks his face; he giggles. "+VO,137,"Hehe! Not you, puppy!"),
 ("k07_mixer",1,S+" "+ME+", on "+SITE+", medium shot. He sticks his head into the opening of a big round orange cement mixer drum and calls inside, his voice echoing. "+VO,121,"Helmet? Hellooo?"),
 ("k08_lunch",1,S+" "+ME+", sitting on "+SITE+", framed from the waist up. He opens a red lunchbox, finds a sandwich, takes a big bite and chews with puffed cheeks, then talks with his mouth full. "+VO,137,"Mmm... also not a helmet."),
 ("k09_sad",1,S+" "+ME+", sitting on a stack of bricks on "+SITE+", framed from the waist up. He rests his chin in his hands, sad, with a big pouty lip and droopy eyes. "+VO,121,"I can't build without my helmet..."),
 ("k10_bird",1,S+" "+ME+", sitting on "+SITE+", framed from the chest up. A small blue cartoon bird lands on top of his yellow hard hat and pecks it, tok tok tok. He looks up with his eyes, confused."+NS,97,""),
 ("k11_found",1,S+" "+ME+", on "+SITE+", framed from the chest up. He slowly reaches up and touches the yellow hard hat on his head, makes a silly surprised face, then giggles. "+VO+" He giggles at the end.",137,"Oh... it's on my head! Hehe!"),
 ("k12_dance",1,S+" "+ME+", on "+SITE+", wide shot showing his whole body. He does a happy silly wiggle dance next to a fluffy brown puppy and a small blue bird, then throws his arms up. "+VO,121,"Helmet on! Let's build!"),
]
NEG="photorealistic, real photo, live action, realistic skin, skin pores, camera footage, webcam, film grain, blurry, low quality, deformed face, text, letters, words"
D=json.load(open("v10/script/cfg_all.json",encoding="utf-8"))[0]; D=dict(D); D["negative"]=NEG
out=[D]; plan=[]
for k,l,p,fr,line in shots:
    if line: p+=f' He says "{line}"'
    plan.append({"key":k,"lora":l,"line":line,"frames":fr})
    for s in ((42,7,123) if l else (42,7)):
        c={"name":f"{k}_s{s}","seed":s,"frames":fr,"width":1024,"height":576,"prompt":p,"lora_strength":0.6 if l else 0.0}
        if s==123: c["sampler"]="euler"
        out.append(c)
json.dump(plan,open("v11/script/shots.json","w",encoding="utf-8"),indent=1)
json.dump(out,open("v11/script/cfg.json","w",encoding="utf-8"),indent=1); print(len(out)-1)

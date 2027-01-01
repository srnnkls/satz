# the table of images with their plain forms
I={}
for v,p in(("sit","are"),("sits","is")):
    for w in("in","on","at","behind","between","above","below","beside","next to","inside","outside","under","on top of","alongside"): I[f"{v} {w}"]=f"{p} {w}"
for v,p in(("live","are"),("lives","is")):
    for w in("in","on","at","behind","beside","next to","inside","outside","under","alongside"): I[f"{v} {w}"]=f"{p} {w}"
for v,a in(("land","go"),("lands","goes"),("landed","went")):
    for w,x in(("in","into"),("on","to"),("at","to")): I[f"{v} {w}"]=f"{a} {x}"
I.update({"lands as":"arrives as","landed as":"arrived as","lands with":"comes with","landed with":"came with",
"load-bearing":"needed","baked in":"built in","baked into":"built into","bakes in":"includes","bake in":"include",
"the gate":"the check","a gate":"a check","gated on":"waiting for","gated by":"allowed by","gated behind":"only with",
"wired to":"connected to","wired into":"connected to","wired up":"connected","wires up":"connects","wire up":"connect",
"guardrail":"limit","guardrails":"limits","lever":"setting","levers":"settings","knob":"setting","knobs":"settings","a dial":"a setting","the dial":"the setting",
"the floor":"the minimum","the ceiling":"the maximum","a seam":"a boundary","the seam":"the boundary","the seams":"the boundaries",
"blast radius":"what it can affect","falls out of":"follows from","fall out of":"follow from","lean on":"rely on","leans on":"relies on","leaning on":"relying on","leaned on":"relied on",
"ride on":"depend on","rides on":"depends on","earns its keep":"is worth having","earn their keep":"are worth having","earns its place":"is needed","earn its place":"be needed","earn their place":"are needed","earned its place":"is needed",
"pulls its weight":"is worth having","carries its weight":"is worth having","carry its weight":"be worth having","heavy lifting":"most of the work","pays for itself":"is worth it","buys you":"gives you","buys us":"gives us","buys nothing":"has no effect",
"the heart of":"the main part of","the spine of":"the main part of","the backbone of":"the main part of","belt and braces":"a second safeguard","belt and suspenders":"a second safeguard","belt-and-braces":"a second safeguard","belt-and-suspenders":"a second safeguard",
"papers over":"hides","paper over":"hide","papering over":"hiding","sharp edge":"problem","sharp edges":"problems","footgun":"easy mistake","footguns":"easy mistakes","bites":"causes trouble",
"quietly":"without a message","loudly":"with an error","drifts":"stops matching","drift from":"stop matching","drift apart":"stop matching","in lockstep":"together","plumbing":"supporting code"})
if __name__=="__main__": print(len(I)); print("{"+", ".join(f"{k}: {v}" for k,v in sorted(I.items()))+"}")

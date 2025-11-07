sounds = {"dog": "bark","cat": "meow"}
#print(sounds)
#print(sounds["dog"])
#if something don't in the sounds,we can do this
#print(sounds.get("cow","moo"))
#or add this to sounds
sounds["cow"] = "moo"
#print(sounds)
#and we can delete it
del sounds["cat"]
print(sounds)
print(sounds.keys())
print(sounds.values())
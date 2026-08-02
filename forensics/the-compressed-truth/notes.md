install hivex  
use hivexml command to turn .dat registry files into readable xml  
use cyberchef to create a recipe that decodes base64 then UTF-16LE  

```cyberchef-json
[
  { "op": "From Base64",
    "args": ["A-Za-z0-9+/=", true, false] },
  { "op": "Decode text",
    "args": ["UTF-16LE (1200)"] }
]
```

manually scanned through xml files and found values of interest
ended up just plugging in identified values until all seven flags passed
identification likely could have been scripted, but trying flags would have
likely remained spray-and-pray

# Pose prompts for the new roster (14 fighters)

The new roster replaces the 12 fighters of the first version (they stay commented out in the code). Attacks and outfits come from `Ataques.ods`.

## How each sheet is made

1. New ChatGPT chat. Attach the fighter's base sheet: `images/Fotos nuevas/Sprites/<Name>_sprite.png`.
2. Paste the **general prompt** from `docs/pose-prompts.md`, then the fighter's block below, then **one sheet list** (A, B, C, D or E) from `docs/pose-prompts.md`.
3. Save it as `images/sprites/<id>/sheet_<X>.png`.

Base sheets A–E are the same for everyone. Sheet D's `special_1..3` use the SPECIAL MOVE line of each block. Sheet F (supers) comes later, from `docs/super-prompts.md`.

## Attacks (from Ataques.ods)

| Fighter | id | Special (Ataque 2) | Super (Ataque final) |
|---|---|---|---|
| Jaime | `jaime` | something with the VPN | a Docker container falls from the sky |
| Borja | `borja` | volleyball spike | his office chair rolls in from behind and hooks the rival |
| Mario | `mario` | bars rise from the floor and hit | pulls out a laptop and fires cryptocoins at the rival |
| Beatriz | `beatriz` | throws a flip phone | Mario Bros piranha plant |
| Arsany | `arsany` | throws hot coffee in the face | the Sphinx rises from the ground and runs the rival over |
| Mido (Mohamed) | `mido` | throws churros / porras | grows giant and stomps |
| Arturo | `arturo` | R2-D2 shoots a laser (R2-D2 is always with him) | summons a robot dog that attacks |
| Alejandro | `al` | the Claude Code mascot appears and attacks | Freddy from FNAF appears and attacks |
| Max | `max` | tennis ball smash | plugs two cables into the rival and electrocutes him |
| Nando | `nando` | a stork drops a dirty nappy | runs the rival over with his BMW X7 |
| Esther | `esther` | throws an invoice | drinks a matcha and summons a laser beam that disintegrates the rival |
| Abdulla | `abdulla` | a drone appears and shoots | Mario or Borja hold the rival while Abdulla hits him |
| Dani | `dani` | pulls a random tool out of his jacket and throws it | a giant "microduck" pecks the rival |
| Adri | `adri` | throws a radio-controlled car that explodes | throws a huge cake |

Balls, phones, coffee, churros and other thrown objects are drawn by the game, not by ChatGPT: the special poses only show the throwing motion, hands empty or holding the object.

## Character blocks

Each block goes after the general prompt. The reference sheet already shows the face and outfit; the block repeats it so ChatGPT doesn't drift.

### Jaime
```
CHARACTER DETAILS: Jaime. Short dark brown hair, light stubble beard, friendly smile. White T-shirt, olive-green cargo trousers with side pockets, white trainers.
SPECIAL MOVE (VPN): special_1: holds an open laptop in his front hand, looking at it. special_2: types on the laptop with the other hand. special_3: pushes the laptop forward with the front arm fully extended toward the rival, as if firing something from the screen.
```

### Borja
```
CHARACTER DETAILS: Borja. Short curly brown hair, full brown beard, athletic build. Red volleyball jersey with white side panels and a white number 7, black sports shorts, black knee pads, white socks, white trainers.
SPECIAL MOVE (volleyball spike, the ball is NOT drawn): special_1: front hand raised above the head as if tossing a ball up, looking up. special_2: jumping, hitting arm pulled far back above the head, back arched. special_3: in the air, hitting arm swung hard forward and down (spike), hand open.
```

### Mario
```
CHARACTER DETAILS: Mario. Very short dark buzz cut, round thin dark glasses, short dark beard, small hoop earring, slim build. Dark navy zip-up tracksuit jacket with white stripes on the sleeves, matching dark navy tracksuit SHORTS with white side stripes (always shorts, never long trousers), white socks, white trainers.
SPECIAL MOVE (summons bars from the floor): special_1: crouched, one palm flat on the floor. special_2: slams the palm down, knees bent. special_3: stands up sweeping the front arm upward, palm up, as if lifting something out of the floor.
```

### Beatriz
```
CHARACTER DETAILS: Beatriz. Long straight bright red hair, round thin glasses, smile. Purple shirt with the sleeves rolled up, black wide trousers with a belt, flashy green patterned socks, white trainers.
SPECIAL MOVE (throws a flip phone): special_1: holds a small closed flip phone in her raised throwing hand, arm pulled back. special_2: throwing arm swinging forward at shoulder height. special_3: follow-through, throwing arm fully extended forward, hand open and empty.
```

### Arsany
```
CHARACTER DETAILS: Arsany. Short dark hair, short beard, smile. Red polo shirt, blue jeans, white trainers.
SPECIAL MOVE (throws hot coffee): special_1: holds a white takeaway coffee cup in the front hand, close to the chest. special_2: pulls the cup back to the side, ready to splash. special_3: swings the cup forward at face height, arm extended, as if splashing its contents at the rival (no liquid drawn).
```

### Mido
```
CHARACTER DETAILS: Mido. Thick dark brown wavy hair swept back, full trimmed dark beard, no glasses, big sturdy build. FC Barcelona style football shirt with dark blue and deep red vertical stripes and yellow trim, black tracksuit trousers with white side stripes, white trainers.
SPECIAL MOVE (throws churros, NOT drawn): special_1: rear hand pulled back at shoulder height, as if holding something small. special_2: throwing arm swinging forward. special_3: throwing arm fully extended forward, hand open.
```

### Arturo
```
CHARACTER DETAILS: Arturo. Short tight dark curls, faded sides, short beard, small silver earring, big smile. Grey long-sleeved T-shirt under a dark green short-sleeved T-shirt, dark jeans, white trainers.
SPECIAL MOVE (orders his robot sidekick to fire, the robot is NOT drawn): special_1: looks down to his side, one hand raised next to the mouth as if calling. special_2: points forward at the rival with the front arm fully extended, index finger out. special_3: same pointing pose, leaning forward, the other fist pumped.
```

### Alejandro
```
CHARACTER DETAILS: Alejandro. Spiky messy brown hair, light stubble. Black leather biker jacket worn open over a black AC/DC T-shirt with the red logo, blue jeans, black boots.
SPECIAL MOVE (summons a little helper, NOT drawn): special_1: snaps his fingers with the front hand raised. special_2: sweeps the front arm forward, palm open, as if sending something toward the rival. special_3: arms crossed, confident smirk.
```

### Max
```
CHARACTER DETAILS: Max. Short brown hair combed up, short brown beard, very big smile, sturdy build. Red Formula 1 style team jacket with black side panels and white stripes on the sleeves (no logos), beige chinos, brown shoes.
SPECIAL MOVE (tennis smash, the ball is NOT drawn): special_1: holds a tennis racket, free hand raised as if tossing a ball. special_2: racket pulled far back behind the head. special_3: racket swung hard forward and down, arm fully extended (serve).
```

### Nando
```
CHARACTER DETAILS: Nando. Short grey hair, short grey beard, smile. Dark navy two-piece suit with the jacket buttoned, white shirt, dark red tie, brown leather shoes, silver watch.
SPECIAL MOVE (calls a stork, NOT drawn): special_1: looks up, front hand shading the eyes. special_2: whistles with two fingers in the mouth, other arm raised pointing up. special_3: points forward at the rival with the front arm extended, grinning.
```

### Esther
```
CHARACTER DETAILS: Esther (a woman). Long straight brown hair with lighter caramel ends, warm smile. Black blazer over a white top, black trousers, pink trainers.
SPECIAL MOVE (throws an invoice): special_1: holds a sheet of paper up in the front hand, reading it. special_2: pulls the paper back to the side, ready to throw. special_3: throwing arm fully extended forward, hand open and empty, stern face.
```

### Abdulla
```
CHARACTER DETAILS: Abdulla. Short black hair, short black beard, brown skin, big smile. Black waistcoat over a white shirt with the sleeves rolled up, black trousers, black shoes.
SPECIAL MOVE (controls a drone, NOT drawn): special_1: holds a small drone remote controller with both hands at chest height. special_2: same, thumbs pushing the sticks, leaning forward. special_3: one arm pointing up and forward at the rival, the controller in the other hand.
```

### Dani
```
CHARACTER DETAILS: Dani. Messy wavy dark brown hair falling on the forehead, cheeky smirk, slim and tall. Tan-brown leather jacket worn open over a white T-shirt, dark blue jeans, brown boots, silver watch.
SPECIAL MOVE (pulls a tool out of his jacket and throws it): special_1: reaches inside the jacket with the rear hand. special_2: pulls out a big wrench, arm raised back to throw. special_3: throwing arm fully extended forward, hand open and empty.
```

### Adri
```
CHARACTER DETAILS: Adri. Short dark brown hair, smile. Pink polo shirt, blue jeans, white trainers.
SPECIAL MOVE (radio-controlled car, the car is NOT drawn): special_1: crouched, placing something small on the floor in front of him. special_2: standing, holding a radio remote controller with both hands, antenna up. special_3: same, thumbs pushing the sticks, leaning forward, excited face.
```

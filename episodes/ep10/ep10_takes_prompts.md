# ep10: اللقطات والبرومبتات

## take1_shop
- job `caf84d7d…` → `videos/ep10_take1_shop.mp4`
- model `cinematic_studio_video_4_0`, 30 s, 1080p 9:16

```
A comedic family drama scene in a Zarqa furniture shop in daylight, opening exactly on the start frame. Umm Fayez (@Image 2), pink hijab, burgundy dress, stands at the left with her phone raised; Hamza (@Image 3), grey plaid shirt, stands behind the green velvet sofa; Firas (@Image 1), teal shirt, stands at its right end. Later a customer couple enters (@Image 4): the wife in a floral cream and blue hijab and long dusty-blue coat, the husband with a moustache and brown leather jacket. Keep the same people, clothes, shop and light throughout.
0.4-3.6 s: Umm Fayez waves her phone and speaks the first line of @Audio 1 to Firas, thrilled.
4.3-7.1 s: Firas straightens his shirt, poses beside the sofa and speaks the second line of @Audio 1, very smug.
7.5-11 s: The customer couple walks in from the left. The wife shows Hamza a photo on her phone and points at the green sofa, delighted. Nobody speaks.
11-12.8 s: The wife sits down on the green sofa and bounces once to test it.
13-15.2 s: She jumps slightly, pricked, and speaks the start of the third line of @Audio 1, reaching between the cushions behind her.
15.5-22.4 s: She pulls out a small white hanging price tag on a string, holds it up and speaks the rest of the third line of @Audio 1, laughing. Firas looks away, guilty; Hamza stares at him.
22.5-25 s: The husband hands Hamza some banknotes. Hamza beams.
25-30 s: Firas and Hamza lift the green sofa together, one at each end, and carry it slowly toward the shop door on the left. Firas strains and looks sadly at the sofa.
Speaking order: Umm Fayez, Firas, then the customer wife. Hamza and the husband never speak. Each person's lips move only during their own lines, in sync with @Audio 1. When cutting to closer shots, frame whoever is speaking. No music, no text.
```

## take2_empty
- job `02626e41…` → `videos/ep10_take2_empty.mp4`
- model `happy_wan`, 20 s, 1080p 9:16

```
One continuous static shot, locked camera, no cuts. Realistic Jordanian family comedy, a furniture shop in the evening, the sofa has been sold. Same faces, clothes and room throughout. All speech is Jordanian Arabic.
0.0-4.0 s: The young man in the teal shirt rubs his sore back and sighs silently. The phone in the woman's hands lights up; she looks at it, curious, and he leans in to look too.
4.3-8.5 s: The woman in the pink hijab types with one finger and reads aloud what she writes, sweet and hopeful: "الطقم راح يا خالتي. ابني بعده موجود."
8.5-12.5 s: Silence. Both stare at the phone, waiting, hopeful, not moving.
12.5-14.5 s: The man in the plaid shirt behind them reaches to the light switch on the wall, the chandelier and all lights go off, and he walks out of frame to the left.
14.5-20.0 s: The shop is dark, with faint blue street light from the window. Only the glow of the phone lights the faces of the woman and the young man, still sitting side by side on the crate. At 15.5 s she leans to him and speaks softly, delighted: "شايف يمّا؟ قرأتها دغري." He slowly turns and looks at her, blank.
Only the woman speaks; the two men never speak. The phone screen is never shown to the camera. Quiet shop, no music, no text.
```

## المونتاج v1 (✅ معتمدة 2026-12-25)
- `fix_shoulder.py`: الكتف المغبّش بلقطة البطاقة صار جاكيت بنّي → `videos/ep10_take1_fixed.mp4`.
- المزامنة: `../dsync.py` مع `sync_take1.json` و`sync_take2.json`. المكساج: `mix_filter.txt` (لقطة المصاري مقرّبة) → `videos/final_v1/ep10_full_v1.mp4` (54.8 ث) → `FINAL/ep10_final.mp4`.

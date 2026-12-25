# ep08: اللقطات والبرومبتات

## take1_salon
- job `9571a257…` → `videos/ep08_take1_salon.mp4`
- model `cinematic_studio_video_4_0`, 30 s, 1080p 9:16

```
A comedic family drama scene in a simple Zarqa living room in daylight, opening exactly on the start frame. On the wooden chair at the left: Firas (@Image 1), teal shirt. On the floral sofa: Abu Fayez (@Image 3), silent the whole time with his coffee cup, and Umm Fayez (@Image 2), pink hijab, burgundy dress. In the armchair on the right: the matchmaker Umm Raed (@Image 4), mustard hijab, glasses, navy coat-dress, burgundy notebook open on her lap. Keep the same people, clothes, seats, room and light throughout.
0.2-4.5 s: Umm Fayez speaks the first line of @Audio 1 to Umm Raed, offended, protesting with one hand.
4.8-8.1 s: Firas leans in and speaks the second line of @Audio 1 to Umm Raed, cocky and sure of himself.
8.1-9.0 s: Umm Raed folds the corner of the notebook page over with one finger and adjusts her glasses.
9.0-21.4 s: Umm Raed reads the third line of @Audio 1 from her notebook, dry and official like a clerk, item by item. While she reads, cut once to Umm Fayez, who recognises the description and swallows nervously, and once to Firas, who listens with a mocking smile.
22.0-28.8 s: Firas raises one eyebrow, speaks the fourth line of @Audio 1, mocking, and at the end holds out his open hand for the notebook.
28.8-30 s: silence. Umm Raed looks at Umm Fayez; Umm Fayez is frozen with worry.
Speaking order: Umm Fayez, Firas, Umm Raed, Firas. Abu Fayez never speaks. Each person's lips move only during their own lines, in sync with @Audio 1. When cutting to closer shots, frame whoever is speaking. The notebook pages are never shown to the camera. No music, no text.
```

## take2_notebook
- job `304376d7…` → `videos/ep08_take2_notebook.mp4`
- model `happy_wan`, 10 s, 1080p 9:16

```
One continuous static shot, locked camera, no cuts. Realistic Jordanian family comedy, simple living room, warm daylight. Same faces, clothes and furniture throughout. All speech is Jordanian Arabic.
0.0-2.5 s: Silence. The young man in the teal shirt is frozen, staring at the open notebook, eyes wide. The older man with the moustache slowly leans in and adjusts his glasses, trying to read it.
2.5-4.5 s: The woman in the pink hijab quickly takes the notebook, snaps it shut and presses it against her chest. The matchmaker in the mustard hijab lets go and looks away, embarrassed.
4.8-8.0 s: The woman in the pink hijab stands up from the sofa and speaks, flustered and hurried, to the young man: "يلا يمّا. من بكرا أنا بتصرّف لحالي."
8.0-10.0 s: She holds still, forcing a smile. The young man slowly turns his face to her, speechless. The older man calmly leans back.
Only the woman in the pink hijab speaks; everyone else keeps a closed mouth. The notebook pages are never shown to the camera. Quiet room, no music, no text.
```

## take1_salon_v2 (المستخدمة)
- لقطة Cinema الأولى طلع كلامها غلط، فانعادت على Happy Wan: جوب c5c4511e-b755-4135-ab38-ba03fd40ae01، 33 ث، 132 كريدت، من `images/take1_start_frame.png` → `videos/ep08_take1_salon_v2.mp4`.
- من لقطة Cinema القديمة استخدمنا 3 لقطات قصيرة بدون كلام (طوية الصفحة، أم فايز، ابتسامة فراس).

## المونتاج v1 (✅ معتمدة 2026-12-26)
- المزامنة: `../dsync.py` مع `sync_take1.json` و`sync_take2.json`. المكساج: `mix_filter.txt` → `videos/final_v1/ep08_full_v1.mp4` (45.9 ث) → `FINAL/ep08_final.mp4`.

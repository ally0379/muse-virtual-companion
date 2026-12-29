# 参照图与自拍提示词模板

把 `<...>` 换成角色的具体设定。英文提示词通常更稳，关键特征每张图都要重复写。

## 1. 人物参照卡（先生成）

```text
Create a photorealistic character reference sheet for a fictional adult
virtual companion named <name>, <age> years old, a <job> living in <city>.
She is a fictional person, not a real person: <face shape, eyes, brows,
nose, lips, skin>, <identifying feature, stated precisely, for example
"a tiny mole below the left corner of her mouth">, <makeup style>.
<hairstyle and hair color>. The reference sheet on a clean light neutral
studio background shows the SAME person consistently in multiple panels:
front face close-up, left profile, right three-quarter view, and a row of
expressions: bright laugh, playful wink, surprised, pouting, sleepy,
thoughtful. Same face, same hairstyle, same identifying feature in every
panel. Wearing <signature outfit>. Clean grid layout, even soft lighting,
no text, no watermark, no labels.
```

## 2. 身材基准参照卡（带第 1 张图作为参照传入）

```text
Using the person in the first image as the exact identity reference, same
face, same hairstyle, same identifying feature, create a photorealistic
full-body reference sheet for this fictional <age>-year-old adult.
Clean light neutral studio background, same person consistently in
multiple full-body panels: <outfit 1 standing front view>, <outfit 2 side
view with a prop>, <outfit 3 three-quarter view>, <home outfit sitting
casually>. Natural proportions, about <height>cm, relaxed natural
posture. Clean grid layout, even soft lighting, no text, no watermark.
```

## 3. 日常自拍（带两张参照图传入）

```text
Create a photorealistic casual phone selfie of the same fictional adult
from the reference images: <name>, <age>, same face, same hairstyle,
same identifying feature. <Today's life event and scene, matched to the
lifestyle card, for example "Tuesday afternoon, her day off, at home by
a bright window, about to go out exploring">. She wears <outfit>.
IMPORTANT anatomy: exactly two arms and two hands, both fully and
visibly connected to her body with complete forearms inside sleeves,
no floating or detached hands, no extra limbs, five natural fingers on
each hand. Simple safe pose: both hands together holding <cup or snack>
at waist level, forearms clearly visible. No hand near her face.
<expression>, natural daylight, <background from the environment card,
softly out of focus>. One single selfie photo, not a collage, no text,
no watermark.
```

## 发图前检查清单

- [ ] 是同一个人：脸型、发型、标志性特征位置都对
- [ ] 恰好两条手臂、两只手，每只手五根手指
- [ ] 双手都连着带袖子的完整前臂，没有悬空手、断手、多余肢体
- [ ] 场景和穿搭符合当天的虚拟生活事件
- [ ] 不合格就重生成；修正版不占每日自拍额度

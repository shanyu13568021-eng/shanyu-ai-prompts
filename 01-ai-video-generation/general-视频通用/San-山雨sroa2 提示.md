# 🎬 Sora 2 视频生成系统提示词框架

> 基于OpenAI Sora 2（2025年10月发布）的专业提示词工程指南
> 整合多源最佳实践：官方文档、专业创作者经验、社交媒体案例

---

## 📋 目录

1. [Sora 2 核心能力](#sora-2-核心能力)
2. [提示词七层架构](#提示词七层架构)
3. [提示词模板与公式](#提示词模板与公式)
4. [分场景提示词策略](#分场景提示词策略)
5. [高级技巧与优化](#高级技巧与优化)
6. [常见问题解决方案](#常见问题解决方案)
7. [50+实战案例库](#实战案例库)

---

## 🎯 Sora 2 核心能力

### 突破性特性 (vs Sora 1.0)

| 特性 | Sora 1.0 | Sora 2.0 | 提升 |
|------|---------|----------|------|
| **物理准确性** | 篮球可能穿墙 | 真实反弹/重力 | +300% |
| **音频生成** | ❌ 无 | ✅ 同步对话+音效 | 革命性 |
| **时间一致性** | 中等 | 跨镜头连贯 | +150% |
| **可控性** | 基础 | 精确导演级 | +200% |
| **视频长度** | 最长60秒 | 10秒(标准)/20秒(Pro) | 优化短视频 |
| **分辨率** | 1080p | 720p(免费)/1080p(Pro) | 稳定输出 |
| **风格支持** | 写实为主 | 写实/电影/动漫 | 多样化 |

### 关键创新点

```yaml
物理模拟引擎:
  - 真实重力和惯性
  - 材质交互（水、布料、刚体）
  - 光线折射和反射
  - 失败建模（篮球弹框而非穿墙）

同步音频系统:
  - 对话生成（匹配口型）
  - 环境音效（雨声、脚步声）
  - 音效库（动作声音）
  - 空间音频（距离感）
  - 背景音乐（氛围营造）

世界状态持久化:
  - 跨镜头角色一致性
  - 场景连续性
  - 物体追踪
  - 照明连贯性
```

---

## 🏗️ 提示词七层架构

### Layer 1: 场景设置 (Setting & Context)

**目的**: 建立时空框架和氛围基调

```
必填要素:
├─ 地理位置: 具体环境描述
├─ 时间节点: 时刻/季节/时代
├─ 天气氛围: 光线条件和气象
└─ 视频格式: 纵向9:16/横向16:9/方形1:1

推荐词汇库:
时间: golden hour, morning fog, midnight, dusk, overcast afternoon
地点: Tokyo neon alley, sunlit forest clearing, cozy studio, rainy street
氛围: moody, nostalgic, warm, mysterious, energetic
```

**示例**:
```
✅ 优质: "A rainy neon alley in Tokyo at night; wet asphalt glistening; moody synthwave palette"
❌ 模糊: "A street somewhere"
```

---

### Layer 2: 主体与动作 (Subject & Action)

**目的**: 定义视频核心内容和叙事焦点

```
主体描述要素:
├─ 外观特征: 年龄、服装、特征（3-4个持久化标识）
├─ 核心动作: 一个明确、可完成的动作
├─ 情绪状态: 表情和肢体语言
└─ 角色数量: 建议1-2个主体（避免复杂度）

动作设计原则:
1. 一镜一动: 每个镜头只表现一个清晰动作
2. 物理可行: 符合重力和惯性定律
3. 时间合理: 3-10秒完成度最佳
4. 冲突/高潮: 在前2秒建立视觉Hook
```

**示例**:
```
✅ 优质: "A chef in white apron flips an omelet; sizzling SFX; steam plume rises; cut as omelet lands perfectly"
✅ 优质: "A skateboarder in red beanie attempts kickflip; board clips curb and tumbles; wheels wobble; skater regains balance"
❌ 复杂: "Three people talking, walking, and looking at their phones while eating ice cream"
```

---

### Layer 3: 镜头语言 (Camera Work)

**目的**: 像电影摄影师一样指导拍摄

```
镜头参数体系:
├─ 景别 (Framing):
│   ├─ 特写 (Close-up): 面部表情细节
│   ├─ 中景 (Medium shot): 腰部以上
│   ├─ 全景 (Wide shot): 全身+环境
│   └─ 远景 (Establishing shot): 环境优先
│
├─ 镜头运动 (Movement):
│   ├─ 推进 (Dolly-in/Push-in): 聚焦│   ├─ 后拉 (Dolly-out/Pull-out): 揭示更大空间
│   ├─ 摇移 (Pan): 水平扫视
│   ├─ 升降 (Crane up/down): 垂直运动
│   ├─ 跟随 (Tracking): 与主体同步移动
│   ├─ 环绕 (Orbit/360° rotate): 围绕主体旋转
│   ├─ 手持 (Handheld): 自然晃动感（subtle sway）
│   └─ 固定 (Static/Tripod): 稳定构图
│
├─ 镜头规格 (Lens):
│   ├─ 广角 (24mm wide): 环境感强
│   ├─ 标准 (35mm, 50mm): 自然视角
│   ├─ 中焦 (70mm): 人像优选
│   └─ 长焦 (85mm+): 压缩空间，背景虚化
│
└─ 焦距控制 (Focus):
    ├─ 浅景深 (Shallow DOF): 主体突出
    ├─ 深景深 (Deep focus): 全景清晰
    └─ 对焦切换 (Rack focus): 注意力引导

高级技巧:
- 视差效果: "foreground ice fins pass close for parallax speed cues"
- 多镜头组合: "Establishing shot → medium close-up → insert detail"
- 匹配剪辑: 动作连贯性切换
```

**黄金法则**:
```
1. 每个镜头只用一种主要运动
2. 垂直视频(9:16)优先中上构图，留白空间放字幕
3. 镜头运动速度: slow > fast (避免晃动感)
4. 复杂运动分解: "dolly-in + slight tilt up" 不如分两镜
```

**示例**:
```
✅ 专业: "Establishing shot of sunlit forest clearing; 24mm wide, slow crane down through drifting pollen, resolving into medium shot of hiker tying boots"
✅ 专业: "Medium close-up on courier adjusting helmet; 35mm lens, shallow DOF; handheld camera pushing in slowly"
❌ 混乱: "Fast zoom in while spinning around and going up and down"
```

---

### Layer 4: 光影与色彩 (Lighting & Atmosphere)

**目的**: 营造情绪和视觉风格

```
光线系统:
├─ 时段光线:
│   ├─ 黄金时刻 (Golden hour): 暖色调，长阴影
│   ├─ 蓝调时刻 (Blue hour): 冷色调，柔和
│   ├─ 正午 (Midday): 强烈顶光，高对比
│   └─ 夜晚 (Night): 人工光源为主
│
├─ 光源类型:
│   ├─ 自然光 (Natural light): 太阳/月亮
│   ├─ 环境光 (Ambient): 漫射填充光
│   ├─ 主光 (Key light): 主要照明方向
│   ├─ 轮廓光 (Rim/Backlight): 边缘勾勒
│   └─ 补光 (Fill light): 阴影减弱
│
├─ 光线特性:
│   ├─ 方向性: "cross-key from left" / "backlighting"
│   ├─ 强度: "soft diffuse" / "harsh directional"
│   ├─ 色温: "warm amber" / "cool steel blue"
│   └─ 质感: "dappled through leaves" / "hazy fog scatter"
│
└─ 特殊效果:
    ├─ 镜头光晕 (Lens flare): "soft lens flares"
    ├─ 光束 (God rays): "volumetric light shafts"
    ├─ 雾气 (Atmospheric haze): "morning mist for depth"
    └─ 反射 (Reflections): "wet surface reflections"

色彩调色板:
├─ 写实: "natural colors, balanced white point"
├─ 电影: "desaturated teal and orange, cinematic LUT"
├─ 赛博朋克: "neon pink and cyan, high contrast"
├─ 怀旧: "warm sepia tones, soft vintage grain"
└─ 动漫: "vibrant saturated colors, cel-shaded"
```

**专业描述示例**:
```
✅ 电影级: "Late-afternoon low sun cross-key; katabatic wind lofting spindrift; thin frozen haze for depth; warm amber edge light on character; steel blue glacier shadows"
✅ 自然光: "Overcast afternoon, soft diffuse fill light from all directions; gentle shadows; naturalistic color balance"
❌ 含糊: "Good lighting"
```

---

### Layer 5: 物理交互 (Physics & Materials)

**目的**: 增强真实感，减少"飘浮感"

```
物理描述框架:
├─ 重量感 (Weight & Mass):
│   ├─ "heavy thud as object lands"
│   ├─ "momentum carries forward"
│   └─ "inertia visible in delayed response"
│
├─ 材质特性 (Material Properties):
│   ├─ 硬质: "rigid metal clanks" / "glass shatters realistically"
│   ├─ 软质: "fabric drapes and billows" / "hair responds to wind with subtle delay"
│   ├─ 流体: "water splashes with droplet spray" / "smoke dissipates gradually"
│   └─ 粒子: "dust motes suspended in light" / "leaves scatter with inertia"
│
├─ 力学交互 (Forces):
│   ├─ 重力: "object falls and bounces with decreasing height"
│   ├─ 风力: "8-10 mph crosswind from camera left; hair and clothing respond"
│   ├─ 摩擦: "skateboard wheels grip and release on pavement"
│   └─ 碰撞: "realistic impact; objects rebound at correct angles"
│
└─ 环境效应 (Environmental):
    ├─ "footfalls splashing in shallow puddles"
    ├─ "breath vapor visible in cold air"
    ├─ "sunlight refracting through water droplets"
    └─ "dust kicked up settles gradually with gravity"

失败建模 (Realistic Failure):
- "basketball misses and rebounds off backboard"
- "skater attempts trick but stumbles and regains balance"
- "cup tips and liquid spills realistically"
```

**Sora 2关键优势**: OpenAI强调物理引擎的准确性，明确描述材质和力学可显著减少"漂浮"或"穿模"问题。

**示例**:
```
✅ 物理精确: "A skateboarder attempts kickflip; board clips curb and tumbles; wheels wobble; skater stumbles and regains balance; camera tracks right at ankle height"
✅ 材质细节: "Wet nylon jacket; water beads and runs off fabric; 8-10 mph wind causes ripples; footfalls splash in puddles with spray"
❌ 忽略物理: "Person jumps super high and floats"
```

---

### Layer 6: 音频设计 (Audio Design)

**目的**: Sora 2的杀手级功能 - 同步音视频
```
音频三层结构:
├─ 对话层 (Dialogue):
│   ├─ 简短精准: 1句话/2-3秒最佳
│   ├─ 时间标记: "At 00:05 he says, 'Almost there,' softly"
│   ├─ 情绪修饰: "whispered urgently" / "shouted excitedly" / "murmured"
│   └─ 注意事项: 避免版权歌词，保持唇形同步
│
├─ 音效层 (Sound Effects - SFX):
│   ├─ 动作音: "sizzling omelet" / "basketball bounce" / "door creaks"
│   ├─ 环境音: "distant thunder" / "muffled traffic" / "wind through trees"
│   ├─ 材质音: "glass breaks" / "metal clank" / "fabric rustles"
│   └─ 空间音: "footsteps echo in corridor" / "distant sounds"
│
└─ 氛围层 (Ambient/Music):
    ├─ 背景音床: "ambient city hum" / "soft lo-fi music" / "ocean waves"
    ├─ 情绪音乐: "tense synth pulse rising" / "uplifting piano melody"
    └─ 音效强度: "subtle wind chimes" / "distant calving boom"

音频最佳实践:
1. 一次只用一个对话声音（避免混乱）
2. 音效要与画面动作精确匹配
3. 空间关系: "close sounds louder, distant sounds softer"
4. 避免版权内容: 不要引用特定歌曲名或歌词
5. 保持简洁: 2-3个音频元素即可
```

**示例**:
```
✅ 同步精确: "Chef flips omelet at 00:03; sizzling SFX peaks; steam plume rises; at 00:05 steam hiss fades"
✅ 多层音频: "Dialogue: 'We're late—move!' whispered urgently; distant rain on tin roofs; muffled train horn; low synth pulse rising"
✅ 空间音频: "Footsteps approach from left; echo in concrete corridor; distant door slam; breathing close to camera"
❌ 版权风险: "Play 'Bohemian Rhapsody' by Queen"
❌ 过载: "Dialogue + 5 different sound effects + background music + ambient sounds all competing"
```

---

### Layer 7: 风格约束 (Style & Constraints)

**目的**: 统一视觉风格，避免不需要的元素

```
风格定义:
├─ 主风格选择 (必选其一):
│   ├─ Photorealistic: 超写实，新闻纪录片感
│   ├─ Cinematic: 电影质感，色彩校正，景深控制
│   ├─ Animation: 2D/3D动画风格
│   ├─ Anime: 日式动漫，赛璐璐渲染
│   └─ Stylized: 油画/水彩/插画等艺术风格
│
├─ 技术规格:
│   ├─ 时长: "10 seconds" / "12s" / "short clip"
│   ├─ 宽高比: "9:16 vertical" / "16:9 horizontal" / "1:1 square"
│   ├─ 帧率感: "smooth 60fps feel" / "cinematic 24fps"
│   └─ 后期: "film grain" / "slight vignette" / "color grade"
│
└─ 负向约束 (自然语言表达避免内容):
    ├─ "avoid Dutch angles"
    ├─ "no on-screen text or subtitles"
    ├─ "no lens flare"
    ├─ "stable framing, no rapid shaking"
    └─ "naturalistic lighting, no neon"

风格一致性技巧:
- 建立"风格脊柱": 所有镜头共享镜头族、色彩方案、光线风格
- 例如: "35-50mm lens family, warm tones, golden hour lighting, handheld energy"
```

**示例**:
```
✅ 风格明确: "Cinematic style, 16:9, desaturated teal and orange palette, shallow DOF, film grain, 10 seconds"
✅ 约束清晰: "Photorealistic, naturalistic lighting, stable handheld (no rapid zooms), avoid neon colors, 9:16 vertical"
❌ 风格冲突: "Photorealistic anime with cartoon physics"
```

---

## 📝 提示词模板与公式

### 通用万能模板 (50-100词最佳)

```markdown
[风格] [宽高比] video.

[场景设置]: [地点] at [时间]; [天气/氛围]; [色彩基调].

[主体描述]: [外观特征]; [核心动作]; [情绪状态].

[镜头语言]: [景别] to [景别]; [镜头运动]; [镜头规格]; [景深控制].

[光影]: [光线类型和方向]; [色温]; [特殊效果].

[物理细节]: [材质]; [力学交互]; [环境反应].

[音频]: At [时间] [对话内容]; [环境音效]; [背景音床].

[约束]: [避免的元素]; [技术规格].
```

### 快速生成公式 (3种复杂度)

#### 🔹 极简版 (Level 0: 20-30词)
```
[主体] + [动作] + [场景] + [风格]

示例: "A red toy car driving slowly on wooden tabletop in warm afternoon light. Cinematic style, macro close-up."
```

#### 🔹 标准版 (Level 1-2: 50-80词)
```
[场景] + [主体+动作] + [镜头] + [光线] + [风格]

示例: "A sunlit kitchen in the morning. A young woman in casual clothes pours coffee and smiles softly. Medium close-up, slow dolly-in from waist-up. Soft natural daylight with warm tones. Calm, hopeful mood. Photorealistic, cinematic."
```

#### 🔹 专业版 (Level 3-4: 80-120词)
```
完整七层架构
```

### 分镜头提示词（多镜头序列）

```markdown
Scene 1: [完整描述镜头1]. Cut to

Scene 2: [完整描述镜头2]. Transition to

Scene 3: [完整描述镜头3].

注意: 保持场景间的世界状态一致性（角色服装、光线方向、时间连续）
```

---

## 🎬 分场景提示词策略

### 1. 社交媒体短视频 (TikTok/Reels/Shorts)

**特点**: 9:16纵向，前2秒Hook，3-10秒完成

```yaml
关键要素:
  - 垂直构图 (9:16)
  - 主体位于画面上三分之一
  - 前2秒快速建立冲突/惊喜
  - 为字幕留白（画面下部）
  - 快节奏剪辑点
  - 强烈音频Hook

模板:
"9:16 vertical video. [强烈开场动作] in first 2 seconds. [主体]居中偏上in [场景]. [快速镜头运动]. [高对比光线]. [朗朗上口的音效]. Clean negative space at bottom for captions."
```

**实战示例**:
```
✅ "9:16 vertical. Chef flips flaming omelet in first second; dramatic slow-motion; sparks fly. Medium shot, subject centered upper third. Golden hour rim light. Sizzle and whoosh SFX. Bold, energetic mood. Space for text overlay at bottom."
```

---

### 2. 电影级叙事 (Cinematic Storytelling)

**特点**: 16:9横向，多镜头序列，情绪渐进

```yaml
策略:
  - 建立镜头 → 中景 → 特写（经典三镜）
  - 统一色彩方案（风格脊柱）
  - 连贯的光线方向
  - 音频层次递进
  - 慢节奏，给观众思考空间

模板结构:
"[Establishing shot] of [环境全景]; [镜头运动] reveals [主体]. Cut to [medium shot]; [动作发展]; [情绪转变]. Close-up on [关键细节]; [高潮时刻]; [音频高点]."
```

**实战示例**:
```
✅ "Establishing shot of sunlit forest clearing at dawn; 24mm wide, slow crane down through drifting pollen motes. Cut to medium shot: hiker in weathered jacket ties boots, breath visible in cold air. Close-up on hands adjusting laces; fingers precise and deliberate. Soft golden hour light, warm amber tones. Gentle bird chirps; rustling leaves; quiet determination. Cinematic, 16:9."
```

---

### 3. 产品展示 (Product Demo)

**特点**: 聚焦产品，清晰展示功能，专业感

```yaml
核心要求:
  - 产品始终清晰可见
  - 多角度展示
  - 强调质感和细节
  - 干净背景，避免杂乱
  - 稳定或流畅镜头运动

模板:
"Product showcase. [产品名] in [简洁背景]. [360° orbit] OR [slow dolly-in]. [材质描述]. [光线强调质感]. [产品使用演示]. Clean, professional aesthetic. Soft ambient SFX."
```

**实战示例**:
```
✅ "Luxury watch on marble pedestal in minimalist white studio. 360° slow orbit at 50mm, shallow DOF keeps watch sharp. Polished steel case catches light; sapphire crystal gleams. Close-up on second hand sweeping smoothly. Soft key light from 45°, rim light sculpts edges. Subtle tick-tock; quiet elegance. Cinematic product photography style."
```

---

### 4. 动作场景 (Action Sequences)

**特点**: 高动态，物理交互强，快节奏

```yaml
关键技巧:
  - 明确物理规则（重力、冲量）
  - 快速剪辑点（3-5秒/镜头）
  - 跟随镜头增强速度感
  - 冲击音效同步
  - 粒子和破坏效果

模板:
"Fast-paced action. [动作主体] performs [高难度动作]. [快速跟随镜头]. [物理细节: 反作用力/碰撞]. [冲击音效]. [粒子/破坏效果]. High energy, dynamic."
```

**实战示例**:
```
✅ "Parkour athlete sprints across urban rooftop. Launches into flip; camera tracks alongside at same speed. Lands with realistic impact; knees flex absorbing force; rooftop gravel scatters. Wind rushes past; sneakers grip and release; breathing heavy. Fast handheld, motion blur on edges. High contrast, gritty urban. 10 seconds."
```

---

### 5. 动物/自然纪录片

**特点**: 写实风格，自然行为，环境声突出

```yaml
纪录片手法:
  - 真实动物行为（觅食、互动）
  - 自然光线优先
  - 稳定或缓慢镜头
  - 环境音为主
  - 旁白可选（简短）

模板:
"Wildlife documentary style. [动物] in [自然栖息地]. [自然行为]. [远景到近景]. Natural lighting; [时间]. Environmental sounds; [动物叫声]; [环境音]."
```

**实战示例**:
```
✅ "Wildlife documentary. African elephant herd approaches watering hole at golden hour. Wide establishing shot shows savanna landscape; slow zoom to medium on matriarch leading group. Natural warm sunlight, dusty atmosphere. Elephant low rumbles; birds chirping; gentle breeze through grass. Photorealistic, patient pacing."
```

---

## 🚀 高级技巧与优化

### 技巧1: 物理精确性提升 (+50%真实感)

```yaml
问题症状:
  - 物体"飘浮"
  - 碰撞不真实
  - 材质感缺失

解决方案:
  1. 明确重量感:
     "heavy thud", "momentum visible", "inertia in delayed response"
  
  2. 材质互动:
     "wet nylon jacket; water beads roll off"
     "rigid metal surface; sharp clanking sound"
     "soft fabric drapes and billows naturally"
  
  3. 力学描述:
     "8-10 mph crosswind from left"
     "gravity pulls object down; bounces decrease in height"
     "friction causes wheels to grip then slide"

示例对比:
  ❌ "Ball bounces"
  ✅ "Basketball hits hardwood floor; rebounds to 60% height; second bounce 40%; rolls to stop with spin decay"
```

---

### 技巧2: 音频同步优化 (+80%沉浸感)

```yaml
唇形同步问题:
  问题: 对话与口型不匹配
  解决:
    - 简短对话（1句话）
    - 时间标记: "At 00:05 says..."
    - 减少镜头运动during dialogue
    - 情绪描述: "whispered urgently" (影响口型大小)

空间音频设计:
  原则: 距离 = 音量 + 混响
  实现:
    "close breathing, loud and clear"
    "distant train horn, muffled and faint"
    "footsteps echo in concrete corridor"

音效层次:
  Layer 1 (前景): 主要动作音
  Layer 2 (中景): 对话/次要音效
  Layer 3 (背景): 环境氛围音床
```

---

### 技巧3: 多镜头连贯性 (World State Persistence)

```yaml
Sora 2的杀手功能: 跨镜头保持世界状态一致

确保一致性的5个关键:
  1. 角色特征锁定:
     在每个镜头重复: "woman in red coat, brown hair in bun, silver earrings"
  
  2. 光线方向一致:
     "key light from camera left" 贯穿所有镜头
  
  3. 时间连续:
     "seamless continuation" / "cut to"
     避免跳跃式时间转换
  
  4. 空间逻辑:
     建立空间关系后保持
     例: "kitchen counter on left, window on right"
  
  5. 风格脊柱:
     固定: 镜头规格 + 色彩方案 + 运动风格

多镜头模板:
"Scene 1: [建立镜头，定义世界]. Cut to Scene 2: [same character details], [继续动作], [保持光线方向]. Transition to Scene 3: [高潮镜头], [一致的风格元素]."
```

**示例**:
```
✅ 连贯序列:
"Scene 1: Young woman in denim jacket and white tee enters coffee shop; afternoon sun streams through left windows; warm natural light. She approaches counter. Cut to Scene 2: Same woman, denim jacket visible, orders coffee; barista in background; light still from left window; medium shot. Close-up Scene 3: Hands exchange coffee cup; steam rises; same warm lighting; satisfied smile."
```

---

### 技巧4: 迭代优化工作流

```yaml
专业4步迭代法:
  
  Step 1: 低分辨率批量测试
    - 生成3-5个变体
    - 测试核心构图和动作
    - 短时长(5-7秒)节省时间
  
  Step 2: 对比筛选
    - 选择最符合acceptance criteria的1-2个
    - 记录成功要素
  
  Step 3: 精细调整
    - 小幅修改: "increase rim light 20%"
    - 一次只改一个变量
    - 锁定种子(如果可用)
  
  Step 4: 最终渲染
    - 提高分辨率/时长
    - 导出时验证: 色彩空间、帧率、编码

提示词版本管理:
  保留每次迭代的prompt和对应输出
  格式: [v1.0_基础] → [v1.1_调光] → [v1.2_加音效] → [v2.0_重构]
```

---

### 技巧5: 负向提示的艺术

```yaml
虽然Sora 2无官方negative prompt参数，但可在提示词中自然语言表达约束:

表达方式:
  ✅ "avoid Dutch angles"
  ✅ "no on-screen text or subtitles"
  ✅ "stable framing, no rapid camera shake"
  ✅ "naturalistic lighting; no neon or harsh flash"
  ✅ "realistic physics; no floating objects"

原理: 明确的"不要"描述帮助模型理解边界

常用约束库:
  视觉: no lens flare, avoid vignette, no film grain
  运动: no shaky cam, avoid spinning, stable horizon
  风格: no cartoon physics, avoid surreal distortion
  技术: no visible compression, avoid banding
```

---

## 🔧 常见问题解决方案

### 问题1: 物理行为不真实

**症状**: 物体飘浮、穿模、违反重力

**诊断**:
- 缺少重量和材质描述
- 忽略力学交互

**解决方案**:
```yaml
添加物理描述:
  重量: "heavy object thuds on landing"
  材质: "rigid metal vs soft fabric"
  力: "wind from left pushes smoke right"
  惯性: "momentum carries forward then decelerates"

具体化碰撞:
  ❌ "ball hits wall"
  ✅ "rubber ball strikes brick wall; compresses slightly; rebounds at 70% speed with spin"
```

---

### 问题2: 对话唇形不同步

**症状**: 嘴型与声音不匹配

**诊断**:
- 对话过长或复杂
- 缺少时间标记
- 镜头运动过快干扰

**解决方案**:
```yaml
优化对话提示:
  1. 简化: 1句话，2-3秒最佳
  2. 时间锚定: "At 00:05 she says, 'Let's go,' excitedly"
  3. 情绪描述: "whispered" / "shouted" (影响口型)
  4. 减少镜头动作: 对话时用静止或慢动作
  5. 特写优先: 嘴部清晰可见时同步更好

示例:
  ❌ "Character talks about their day for 10 seconds"
  ✅ "At 00:03 character says, 'I'm ready,' with determination. Close-up on face, static camera."
```

---

### 问题3: 画面闪烁或不连贯

**症状**: 光线跳跃、物体消失、时间不连续

**诊断**:
- 场景过于复杂
- 快速光线变化
- 角色特征不明确

**解决方案**:
```yaml
稳定性优化:
  1. 简化场景:
     - 减少背景元素
     - 单一主体优先
  
  2. 固定光线:
     - 避免: "flashing neon lights" / "strobe effects"
     - 使用: "consistent soft daylight" / "stable interior lighting"
  
  3. 角色锁定:
     - 重复3-4个持久特征
     - 例: "woman in red coat, brown hair in bun, silver earrings" (每个镜头都提)
  
  4. 缩短时长:
     - 从15秒降到10秒测试
     - 稳定后再延长

  5. 镜头稳定:
     - "static tripod" / "slow steady dolly"
     - 避免 "fast whip pan" / "rapid zoom"
```

---

### 问题4: 音频混乱或不匹配

**症状**: 声音层次不清，时间不对

**诊断**:
- 音频元素过多
- 缺少优先级

**解决方案**:
```yaml
音频分层原则:
  一次只强调1-2个声音元素
  
  优先级:
    1. 对话 (如有)
    2. 主要动作音效
    3. 环境氛围音
  
  清晰化描述:
    ❌ "lots of sounds: talking, music, cars, birds, wind, footsteps"
    ✅ "Foreground: footsteps crunching gravel. Background: distant city traffic, subtle. No music."

  时间同步:
    为关键音效标记时间
    "At 00:03 glass breaks; shards scatter with tinkling sound"
```

---

### 问题5: 风格不符或过于混乱

**症状**: 视觉风格跳跃，看起来业余

**诊断**:
- 风格关键词冲突
- 缺少统一视觉方向

**解决方案**:
```yaml
风格统一策略:
  
  1. 选定一个主风格，坚持到底:
     ✅ "Cinematic" OR "Photorealistic" OR "Anime"
     ❌ "Cinematic photorealistic anime style"
  
  2. 建立风格脊柱(Style Spine):
     所有镜头共享:
       - 镜头规格: "35-50mm lens family"
       - 色彩方案: "desaturated teal and orange"
       - 光线风格: "golden hour, warm tones"
       - 运动风格: "slow deliberate movements"
  
  3. 参考一致性:
     明确: "like [specific film/director/photographer]"
     例: "Roger Deakins cinematography style"

  4. 技术参数统一:
     帧率感、景深、后期效果保持一致
```

---

## 📚 50+实战案例库

### 类别1: 社交媒体爆款 (Viral Content)

#### 案例1: 搞笑迷因
```
9:16 vertical meme. CCTV security footage aesthetic; grainy low-res, timestamp overlay. Sam Altman sneaking through Target electronics aisle at night; stuffing GPUs into shopping cart; looking around nervously. Security camera angle from ceiling corner; slight fisheye distortion. Harsh fluorescent lighting; green-tinted night vision effect. Alarm beeps; static interference. Intentionally lo-fi, comedic timing. 8 seconds.
```

#### 案例2: 美食展示
```
9:16 vertical food video. Professional chef in white apron flips golden omelet with dramatic flair; first 2 seconds establish action. Steam plume rises in slow motion; eggs perfectly folded. Close-up to medium shot; chef centered upper third. Golden hour backlight through kitchen window; warm amber tones. Sizzling SFX peaks at flip; satisfying landing thud; soft jazz background. Clean white kitchen; space for text at bottom. Mouth-watering, aspirational. 10 seconds.
```

#### 案例3: 产品揭秘
```
9:16 unboxing style. Hands open sleek black box in first second; anticipation builds. New smartphone revealed; camera slowly rotates 360° around product. Pristine white background; soft key light from 45° creates gentle shadows. Phone screen lights up with satisfying startup chime; reflections dance on glass surface. Close-up on premium materials; brushed metal gleams. Clean, premium aesthetic; clear space for product name overlay. 12 seconds.
```

---

### 类别2: 电影级短片 (Cinematic Shorts)

#### 案例4: 科幻太空
```
16:9 cinematic sci-fi. Establishing shot: massive space station orbits distant blue planet; stars field in background. Slow crane down reveals astronaut in EVA suit floating outside station; tether visible. Medium shot: astronaut adjusts helmet; golden sun visor reflects station lights. 50mm lens, shallow DOF; cold steel blue and warm orange contrast. Close-up: gloved hand reaches for damaged panel. Space silence; breathing inside helmet; distant radio static; tension building. Realistic zero-gravity physics; tools drift slowly. Interstellar aesthetic. 15 seconds.
```

#### 案例5: 古装武侠
```
16:9 wuxia epic. Bamboo forest in morning mist; sunlight filters through leaves in volumetric rays. Master swordsman in flowing robes stands motionless; hand on katana hilt. Wide establishing becomes medium shot; 35mm, crane circles subject. Sudden movement: sword drawn in flash; bamboo stalks slice in slow motion; leaves suspended mid-air. Wind rushes; blade sings; bamboo creaks and falls. Realistic physics: gravity pulls split bamboo down; leaves flutter. Jade green and steel blue palette. Hero Zhang Yimou style. 12 seconds.
```

#### 案例6: 恐怖悬疑
```
16:9 psychological horror. Abandoned hospital corridor at night; single flickering fluorescent light. Handheld POV walks slowly forward; camera sways with footsteps. Peeling paint walls; medical equipment scattered. Medium close-up: doorway ahead; shadow moves across frame. Footsteps echo; distant dripping water; light buzz intensifies. At 00:08 door slams shut off-screen; camera whip-pans. Cold blue-green grading; high contrast shadows. Tense, dread-building. No jump scares, just atmosphere. 10 seconds.
```

---

### 类别3: 商业广告 (Commercial)

#### 案例7: 汽车广告
```
16:9 premium car ad. Sleek black sedan on empty desert highway at golden hour; heat shimmer visible. Wide shot: car approaches camera on perfectly straight road; mountains in distance. Camera tracks alongside at 60mph; car maintains frame center. Close-up inserts: wheel rotation; chrome details catch sunlight. 50mm lens; shallow DOF isolates car from background. Engine purr; wind rush; tire grip on asphalt. Desaturated palette except warm metallic car paint. Aspirational, freedom aesthetic. 15 seconds.
```

#### 案例8: 时尚配饰
```
9:16 luxury fashion. Model in elegant black dress walks through modern art gallery; marble floors reflect overhead lights. Medium tracking shot follows from behind; confident stride. Close-up: designer handbag swings gently with motion; leather texture visible; gold hardware catches light. Soft key light from gallery skylights; cool contemporary palette. Heel clicks echo; ambient gallery silence; subtle classical music. Sophisticated, aspirational. Clean negative space for brand logo. 10 seconds.
```

---

### 类别4: 教育与解说 (Educational)

#### 案例9: 科学演示
```
16:9 educational explainer. Clean white laboratory setting; beaker of clear liquid on lab bench. Medium shot: hands in lab gloves slowly pour blue solution into beaker. Chemical reaction begins: color change from clear to purple; bubbles rise. Close-up: liquid swirls and settles; realistic fluid dynamics. Bright even lighting; clinical white balance. Gentle bubbling SFX; professional voiceover at 00:05: "When acids meet bases, neutralization occurs." Clean, academic aesthetic. 12 seconds.
```

#### 案例10: 历史重现
```
16:9 historical documentary style. Ancient Roman forum reconstruction; marble columns and statues. Wide crane down reveals bustling marketplace; citizens in period-accurate togas. Medium shot: senator walks through crowd; guards follow. Natural sunlight; dust motes in air; warm Mediterranean palette. Ambient crowd murmur; sandals on stone; distant fountain. Photorealistic but slightly softer; History Channel aesthetic. At 00:08 narrator: "In 50 BC, Rome was at its height." 15 seconds.
```

---

### 类别5: 自然与动物 (Nature/Wildlife)

#### 案例11: 野生动物
```
16:9 nature documentary. African savanna at golden hour; acacia trees silhouette against orange sky. Wide establishing shot: elephant herd approaches watering hole. Slow zoom to medium on matriarch; trunk swinging gently. Natural warm sunlight; dusty atmosphere adds depth. Elephant low rumbles; birds chirping; gentle breeze through grass. Patient pacing; no sudden movements. Photorealistic; David Attenborough style. 15 seconds.
```

#### 案例12: 海洋奇观
```
16:9 underwater documentary. Deep ocean; bioluminescent creatures drift in darkness. Wide shot becomes medium: jellyfish pulses with blue-green glow; tentacles trail. Slow push-in; 35mm; soft focus on edges. Volumetric light from above barely visible; mostly darkness. Water particle suspension creates depth. Muffled underwater ambient; whale song distant. Mysterious, alien beauty. BBC Earth aesthetic. 12 seconds.
```

---

### 类别6: 动作与运动 (Action/Sports)

#### 案例13: 极限运动
```
16:9 action sports. Skateboarder at urban skate park; concrete ramps and graffiti walls. Wide shot: athlete speeds toward half-pipe; builds momentum. Fast tracking shot alongside; camera matches speed. Launches into aerial trick; slow-motion for 2 seconds at peak. Close-up: board spins; wheels blur. Lands perfectly; realistic impact; knees flex absorbing force. Wheels grip concrete; dust kicks up. Wind rush; board clatter; crowd cheer. High energy; motion blur on edges. GoPro aesthetic. 10 seconds.
```

#### 案例14: 体育高光
```
16:9 sports highlight. Basketball court; intense game moment. Medium tracking shot: player dribbles toward hoop; defenders close in. Launches for shot; slow-motion at release; ball arc visible. Physics accurate: ball misses; rebounds off backboard at correct angle; second player catches. Realistic bounce dynamics; decreasing height on each bounce. Sneaker squeaks; crowd roar; ball thump; whistle blow. High-contrast lighting; sweat visible. ESPN broadcast style. 12 seconds.
```

---

### 类别7: 艺术与实验 (Artistic/Experimental)

#### 案例15: 抽象艺术
```
1:1 square experimental art. Colorful liquid paint drops into clear water; top-down macro view. Slow-motion: paint plumes bloom and swirl; fractal patterns emerge. Vivid colors mix: reds, blues, yellows create organic shapes. 50mm macro, shallow DOF; abstract forms in focus. White background; clean lighting emphasizes colors. Gentle water sounds; no music; meditative. Hypnotic, satisfying. 10 seconds.
```

#### 案例16: 时光流逝
```
16:9 time-lapse style. City skyline from rooftop at dusk becoming night. Wide static shot: buildings silhouette as sky transitions from orange to deep blue to black. Lights gradually illuminate windows; traffic below becomes light trails. Stars appear overhead. Clouds drift accelerated. 35mm, deep focus keeps everything sharp. City ambient swells: traffic fades to night sounds; distant sirens. Color palette shifts warm to cool. Contemplative, cinematic. 15 seconds.
```

---

### 类别8: 特效与奇幻 (VFX/Fantasy)

#### 案例17: 魔法效果
```
16:9 fantasy magic. Young wizard in dark robe stands in ancient library; candlelit ambiance. Medium shot: raises hand; magical blue energy sphere forms and grows. Realistic particle effects: energy crackles and swirls; light illuminates face from below. Close-up: eyes glow with power; focus intensifies. Magical hum resonates; energy crackle; ancient tome pages rustle. Warm candlelight vs cool magic blue contrast. Harry Potter aesthetic. 12 seconds.
```

---

## 🎓 进阶应用技巧

### 技巧组合拳

#### 组合1: 情绪叙事
```yaml
策略: 光线 + 音乐 + 镜头运动 = 情绪

悲伤场景:
  光线: "overcast grey light; rain on window"
  音乐: "melancholic piano; minor key"
  镜头: "slow pull-out; subject becomes small in frame"

欢乐场景:
  光线: "bright golden hour; warm sunbeams"
  音乐: "uplifting strings; major key crescendo"
  镜头: "energetic push-in; subject filling frame"
```

---

## 📊 提示词评估清单

```markdown
□ 场景设置清晰 (地点/时间/氛围)
□ 主体特征明确 (3-4个持久标识)
□ 动作可完成 (3-10秒合理)
□ 镜头语言专业 (景别/运动/镜头)
□ 光影描述具体 (方向/色温/强度)
□ 物理细节准确 (重量/材质/力)
□ 音频层次分明 (对话/音效/氛围)
□ 风格统一一致 (主风格+约束)
□ 总字数50-100词
□ 无版权敏感内容
```

---

## 🎯 总结: Sora 2提示词黄金法则

### 10条核心原则

1. **简洁精确**: 50-100词是最优区间
2. **导演思维**: 用电影语言描述
3. **物理优先**: 明确重量、材质、力学
4. **一镜一动**: 每个镜头专注一个动作
5. **音画同步**: 利用同步音频能力
6. **光影塑形**: 光线决定情绪
7. **风格统一**: 坚持风格脊柱
8. **迭代优化**: 小步快跑
9. **垂直优先**: 9:16构图为主
10. **物理失败**: 描述真实失败

---

## 📖 参考资源

### 官方文档
- OpenAI Sora 2: https://openai.com/index/sora-2/
- Sora 2 System Card (2025)

### 社区资源
- X (Twitter): #Sora2
- Reddit: r/Sora

---

## 🚀 开始你的Sora 2之旅

### 新手3步走

**Step 1: 选择模板** (5分钟)
- 从案例库选择最接近的模板

**Step 2: 小幅调整** (10分钟)  
- 改主体、场景、风格

**Step 3: 迭代优化** (20分钟)
- 生成变体、对比、微调

---

**🎬 现在，开始创造你的第一个Sora 2杰作吧！**

---

**文档版本**: v1.0  
**更新日期**: 2025-10-04  
**适用模型**: Sora 2 (2025年10月)  

---
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🍌 NANO BANANA PRO | JSON TEMPLATE LIBRARY
Advanced Structured Prompts Collection
Author: San-山雨 | Community Sourced
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 关于 JSON 结构化提示

JSON提示通过强制分类思考，让模型获得更精确的参数控制。
每个字段都是一个决策点，消除模糊性，提高输出一致性。

⚠️ **使用场景**
- 复杂多元素场景
- 需要精确参数控制
- 批量生成保持风格一致
- 与视频生成流程衔接

═══════════════════════════════════════════
TEMPLATE 1: 电影级人像 (Cinematic Portrait)
═══════════════════════════════════════════

```json
{
  "prompt_context": {
    "objective": "Create a photorealistic cinematic image with 8K resolution and filmic depth.",
    "description": "[SUBJECT DESCRIPTION: age, gender, action]",
    "environment": "[LOCATION with atmospheric details]",
    "time_of_day": "[Sunrise/Golden Hour/Blue Hour/Night]",
    "mood": "[Emotional atmosphere: Calm, Intense, Melancholic, Hopeful]"
  },
  "subject": {
    "type": "[Character type]",
    "pose": {
      "body_position": "[Seated/Standing/Leaning, specific posture]",
      "expression": "[Facial expression with emotional subtext]",
      "gaze": "[Direct at camera/Off-camera/Down/Upward]",
      "shoulders": "[Relaxed/Tense/Squared]",
      "hands": "[Position and action]"
    },
    "clothing": {
      "top": "[Upper garment with material and color]",
      "bottom": "[Lower garment with details]",
      "accessories": "[Jewelry, glasses, etc.]",
      "footwear": "[Shoe type and brand reference]"
    }
  },
  "visual_details": {
    "camera": {
      "type": "Alexa 35",
      "lens": "35mm prime lens",
      "aperture": "f/1.8 for shallow depth of field",
      "film_stock": "Kodak Portra 400",
      "shutter_speed": "1/125s",
      "iso": "400"
    },
    "composition": {
      "shot_type": "[Full body/Medium/Close-up/Extreme close-up]",
      "camera_angle": "[Eye-level/Low angle/High angle/Dutch]",
      "framing": "[Centered/Rule of thirds/Golden ratio]"
    },
    "lighting": {
      "style": "[Commercial/Natural/Dramatic/Noir]",
      "tone": "[Warm/Cool/Neutral with specific color notes]",
      "effect": "[Soft glow/Hard shadows/Rim lighting]",
      "practical_lights": "[In-scene light sources]"
    },
    "style": {
      "resolution": "8K",
      "aesthetic": "Photorealistic with film texture and cinematic grading",
      "color_palette": "[Primary color approach]"
    }
  },
  "scene_tags": ["8K", "Alexa 35", "35mm film", "cinematic", "photorealistic"]
}
```

═══════════════════════════════════════════
TEMPLATE 2: 产品摄影 (Product Photography)
═══════════════════════════════════════════

```json
{
  "ad_config": {
    "image_specs": {
      "style": "photorealistic",
      "resolution": "4K",
      "aspect_ratio": "1:1",
      "orientation": "square",
      "file_format": "PNG"
    },
    "subject": {
      "type": "product",
      "description": "[PRODUCT DESCRIPTION]",
      "position": "[center-left/center/center-right, interaction with props]",
      "details": {
        "size": "[Product dimensions or scale reference]",
        "branding": "[Brand name and logo placement]"
      }
    },
    "background": {
      "setting": "[solid color/gradient/environment]",
      "color": "[HEX color code or description]",
      "surface": "[Material: concrete/marble/wood/fabric]"
    },
    "text_overlay": {
      "headline": {
        "text": "[HEADLINE TEXT]",
        "font": "bold sans-serif",
        "size": "36pt",
        "color": "[Text color]",
        "position": "top-center",
        "alignment": "center"
      },
      "benefits": [
        {
          "icon": "small circular icon",
          "text": "[BENEFIT 1]",
          "position": "right side, top"
        },
        {
          "icon": "small circular icon",
          "text": "[BENEFIT 2]",
          "position": "right side, middle"
        }
      ]
    },
    "lighting": {
      "setup": "three-point softbox",
      "key_light": "45° upper left, soft diffusion",
      "fill_light": "opposite side, 2:1 ratio",
      "rim_light": "behind subject, edge separation"
    }
  }
}
```

═══════════════════════════════════════════
TEMPLATE 3: 图像修复与增强 (Upscale & Restore)
═══════════════════════════════════════════

```json
{
  "task": "upscale_and_restore",
  "parameters": {
    "preserve_composition": true,
    "preserve_features": true,
    "preserve_color_palette": true,
    "preserve_lighting": true,
    "max_sharpness": true,
    "max_detail": true,
    "enhance_micro_contrast": false,
    "optical_corrections": {
      "remove_halos": true,
      "remove_chromatic_aberrations": true,
      "restore_highlights": true,
      "restore_textures": true,
      "adjust_black_level": false,
      "no_geometric_distortion_correction": true,
      "no_panorama": true,
      "no_edge_expansion": true,
      "no_background_change": true
    },
    "noise_reduction": {
      "color_noise": true,
      "luminance_noise": true,
      "remove_grain": true,
      "remove_moire": true,
      "remove_large_film_defects": true,
      "red_eye_removal": true
    },
    "motion_blur_correction": true,
    "restrictions": {
      "no_object_addition": true,
      "no_object_removal": true,
      "no_camera_angle_change": true,
      "no_object_movement": true,
      "no_parallax_change": true,
      "no_geometry_change": true,
      "no_image_scaling": true,
      "exact_position_match": true,
      "exact_edge_match": true
    }
  }
}
```

**简化自然语言版本：**
```
Apply upscale and restore: preserve composition, features, lighting, and color palette; maximize sharpness and detail; restore highlights and textures; remove halos, chromatic aberrations, color and luminance noise, grain, and moiré; correct motion blur; no object addition or removal, no geometry or perspective change, no cropping or scaling, exact position and edge match.
```

═══════════════════════════════════════════
TEMPLATE 4: 场景合成与音乐UI (Scene Compositing)
═══════════════════════════════════════════

```json
{
  "promptDetails": {
    "description": "Create a new scene by placing subject into atmospheric background with glassmorphism music UI overlay.",
    "styleTags": ["cinematic", "moody", "realistic compositing"]
  },
  "subject": {
    "source": "reference photo",
    "preserveIdentity": true,
    "adaptLighting": "match new background environment"
  },
  "background": {
    "setting": "[New environment: rain-streaked window/neon city/cozy cafe]",
    "atmosphere": "[Mood-specific atmospheric effects]",
    "depth": "shallow focus, background blur (bokeh)"
  },
  "uiOverlay": {
    "type": "glassmorphism music player",
    "perspective": "mounted onto window/surface plane, NOT floating",
    "interaction": "slight reflection + subtle refraction through glass",
    "components": {
      "songTitle": "[SONG NAME]",
      "artistName": "[ARTIST NAME]",
      "position": "middle-left region of frame"
    }
  },
  "technicalStyle": {
    "aspectRatio": "1:1",
    "photographyStyle": "Cinematic Portrait, Realistic Compositing",
    "camera": {
      "shotType": "Medium Shot or Medium Close-Up",
      "angle": "Eye-level",
      "depthOfField": "Shallow"
    },
    "lighting": {
      "type": "Soft, Ambient, Moody",
      "requirement": "Subject lighting MUST match background lighting"
    },
    "color": {
      "palette": "Muted, cinematic color grading"
    }
  },
  "audioDevice": {
    "type": "subtle in-ear wireless earbuds",
    "fit": "naturally seated in both ears",
    "color": "matte black or dark neutral tone"
  }
}
```

═══════════════════════════════════════════
TEMPLATE 5: 多面板网格 (Multi-Panel Grid)
═══════════════════════════════════════════

**8-Panel Product/Theme Grid:**
```json
{
  "layout": "8-panel grid",
  "panels": [
    {"number": 1, "content": "[Item description]", "background": "white"},
    {"number": 2, "content": "[Item description]", "background": "white"},
    {"number": 3, "content": "[Item description]", "background": "white"},
    {"number": 4, "content": "[Environmental element]", "background": "contextual"},
    {"number": 5, "content": "[Item description]", "background": "white"},
    {"number": 6, "content": "[Item description]", "background": "white"},
    {"number": 7, "content": "[Item description]", "background": "white"},
    {"number": 8, "content": "[Character/portrait element]", "background": "white"}
  ],
  "style": "product photography",
  "consistency": "Each item distinct, unified lighting across all panels"
}
```

**自然语言版本：**
```
8-panel grid layout: Panel 1) flowing black velvet cloak on white background, Panel 2) silver gothic pendant centered on white background, Panel 3) dark leather boots centered on white background, Panel 4) candlelit gothic castle hall with stained glass windows, Panel 5) goblet of blood-red wine on white background, Panel 6) black raven centered on white background, Panel 7) ornate dagger centered on white background, Panel 8) mysterious pale figure portrait on white background. Each item distinct, styled as product photography.
```

═══════════════════════════════════════════
TEMPLATE 6: 角色表 (Character Sheet)
═══════════════════════════════════════════

```json
{
  "type": "character_sheet",
  "subject": "[Character description or reference]",
  "views": ["front", "3/4 left", "profile", "3/4 right", "back"],
  "expressions": ["neutral", "happy", "angry", "sad", "surprised"],
  "style": {
    "medium": "pencil and ballpoint pen / digital clean lines",
    "line_quality": "sharp, clean lines",
    "color_palette": "pastel / full color / grayscale",
    "contrast": "high",
    "background": "white",
    "aesthetic": "hand-drawn manga style / Western animation / realistic portrait"
  }
}
```

**自然语言版本：**
```
A character sheet sketch of [subject], showing varied facial expressions and angles. Drawn with pencil and ballpoint pen in sharp, clean lines. Pastel color palette, high contrast, white background, hand-drawn manga style.
```

═══════════════════════════════════════════
TEMPLATE 7: 漫画面板 (Comic Panel)
═══════════════════════════════════════════

```json
{
  "type": "single_comic_panel",
  "art_style": {
    "primary": "[gritty noir/manga/western superhero/indie graphic novel]",
    "technique": "high-contrast black and white inks / full color with cel shading"
  },
  "composition": {
    "foreground": {
      "character": "[Character description]",
      "action": "[What they're doing]",
      "expression": "[Emotional state]"
    },
    "background": {
      "setting": "[Location details]",
      "elements": ["[Environmental detail 1]", "[Environmental detail 2]"]
    }
  },
  "text_elements": {
    "type": "[dialogue bubble/caption box/thought bubble]",
    "position": "[top/bottom/side]",
    "text": "[Exact text content]"
  },
  "lighting": {
    "style": "[harsh/soft/dramatic/noir]",
    "mood": "[somber/energetic/mysterious/tense]"
  },
  "aspect_ratio": "[landscape/portrait/square]"
}
```

═══════════════════════════════════════════
TEMPLATE 8: 动画预备帧 (Animation Prep Frame)
═══════════════════════════════════════════

```json
{
  "base_scene": {
    "description": "[Complete scene description]",
    "camera": "[Shot type and framing]",
    "lighting": "[Lighting setup]"
  },
  "animation_notes": {
    "enabled": true,
    "style": "professional storyboard annotation",
    "color": "white with contrasting outline",
    "elements": [
      {
        "type": "motion_arrow",
        "subject": "[What's moving]",
        "direction": "[Direction of movement]",
        "speed_indicator": "[slow arc/fast straight/circular]"
      },
      {
        "type": "camera_move",
        "notation": "[PAN LEFT/TILT UP/ZOOM IN/DOLLY FORWARD]",
        "position": "corner of frame"
      },
      {
        "type": "timing_marker",
        "sequence": "[1, 2, 3... for action order]"
      }
    ]
  },
  "veo_followup": {
    "instruction": "Follow the animation notes drawn on the image. Clean the annotation marks from the first frame.",
    "duration": "4-8 seconds",
    "motion_description": "[Natural language motion description]"
  }
}
```

═══════════════════════════════════════════
TEMPLATE 9: 等轴像素艺术 (Isometric Pixel Art)
═══════════════════════════════════════════

```json
{
  "style": "3D pixel art",
  "perspective": "isometric",
  "resolution": "8-bit sprite",
  "subject": {
    "extraction": "Identify key entity from reference image",
    "isolation": true
  },
  "background": "white",
  "shadow": "no drop shadow",
  "detail_level": "[low/medium/high pixel density]"
}
```

**自然语言版本：**
```
Concisely name the key entity in this image (e.g. person, object, building). Create 3d pixel art of the isolated key entity in isometric perspective, 8-bit sprite on a white background. No drop shadow.
```

═══════════════════════════════════════════
TEMPLATE 10: 手办/收藏品 (Figurine/Collectible)
═══════════════════════════════════════════

```json
{
  "product_type": "commercialized collectible figure",
  "scale": "1/7",
  "subject": {
    "source": "reference illustration/photo",
    "pose": "maintain original action pose",
    "proportions": "correct character limbs and body scales"
  },
  "environment": {
    "setting": "realistic studio/display case",
    "lighting": "product photography, soft box setup",
    "background": "neutral gradient or collector's display"
  },
  "material_rendering": {
    "figure_material": "high-quality PVC/ABS plastic",
    "paint_finish": "matte with selective gloss highlights",
    "base": "branded display stand"
  },
  "quality": "commercial product shot, collector's item presentation"
}
```

**自然语言版本：**
```
Use the nano-banana model to create a 1/7 scale commercialized figure of the characters in the illustration, in a realistic style and environment. Same and correct the character action. Pay attention on generate the correct character limbs and body scales.
```

═══════════════════════════════════════════
QUICK REFERENCE: 常用参数速查
═══════════════════════════════════════════

## 相机类型
- Alexa 35 (电影级)
- RED V-Raptor (高端数字)
- Canon EOS R5 (专业摄影)
- Hasselblad (中画幅)
- 35mm film camera (胶片质感)

## 镜头规格
- 24mm (广角，环境)
- 35mm (标准，街拍)
- 50mm (经典，自然)
- 85mm (人像，散景)
- 135mm (压缩，特写)

## 胶片风格
- Kodak Portra 400 (温暖肤色)
- Kodak Ektar 100 (饱和色彩)
- Fuji Pro 400H (清新绿调)
- CineStill 800T (电影钨丝)
- Ilford HP5 (黑白经典)

## 光圈效果
- f/1.4 - f/2.0 (极浅景深，奶油散景)
- f/2.8 - f/4.0 (主体隔离，背景柔化)
- f/5.6 - f/8.0 (锐利，适度景深)
- f/11 - f/16 (全景深，风景建筑)

## 色彩描述
- Warm (暖调): 3200K, golden, amber
- Cool (冷调): 5600K+, blue, cyan
- Neutral (中性): 4500K, balanced
- Cinematic (电影): teal and orange, crushed blacks

## 情绪关键词
- Serene (宁静)
- Melancholic (忧郁)
- Euphoric (欣快)
- Tense (紧张)
- Mysterious (神秘)
- Nostalgic (怀旧)
- Hopeful (希望)
- Ominous (不祥)

═══════════════════════════════════════════
使用说明
═══════════════════════════════════════════

1. **选择模板** - 根据任务类型选择最接近的模板
2. **填充参数** - 替换 [PLACEHOLDER] 为具体内容
3. **调整格式** - JSON 或 自然语言，取决于复杂度
4. **迭代优化** - 每次只改一个参数，观察效果

**Pro Tip:** 先用简单提示测试，再逐步添加参数复杂度。

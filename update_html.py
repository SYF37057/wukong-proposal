#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re

# 读取文件
with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Slide14: 使用正确的文本（AI 原生产品矩阵 - 无空格）
slide14_pattern = r'(<!-- Slide14: Advantage4 -->\n<div class="slide slide-content" id="slide-14">\n <h2>优势四：智能协同 — AI 原生产品矩阵</h2>\n <ul>\n.*?</div>\n\n<!-- Slide15: Section4 -->)'

slide14_replacement = '''<!-- Slide14: Advantage4 -->
<div class="slide slide-content" id="slide-14">
 <h2>优势四：智能协同 — AI 原生产品矩阵</h2>
 <div class="two-column">
  <div class="column">
   <h4 style="color:#00f2fe; margin-bottom:15px;">RealDoc 真经系统</h4>
   <img src="generated_image_1774233586599.jpg" alt="RealDoc 概念图" style="max-width:100%; border-radius:12px; border:1px solid rgba(0,242,254,0.3); box-shadow:0 8px 32px rgba(0,242,254,0.2); margin-bottom:15px;">
   <ul>
    <li>AI-Native 文件系统，支持过程导向保存</li>
    <li>百页文档秒级解析，结构化提取关键信息</li>
    <li>从聊天到任务执行，完整记录工作过程</li>
   </ul>
  </div>
  <div class="column">
   <h4 style="color:#00f2fe; margin-bottom:15px;">DingTalk CLI</h4>
   <img src="generated_image_1774233610803.jpg" alt="CLI 界面图" style="max-width:100%; border-radius:12px; border:1px solid rgba(0,242,254,0.3); box-shadow:0 8px 32px rgba(0,242,254,0.2); margin-bottom:15px;">
   <ul>
    <li>一行命令连接企业一切：人、财、物、事</li>
    <li>GUI 转 CLI，让 AI 可理解和执行流程</li>
    <li>植入手机、电脑、手表、IoT 设备</li>
   </ul>
  </div>
 </div>
 <div style="margin-top:25px;">
  <ul>
   <li><strong>AI 听记：</strong>方言识别 15 种，同声传译 79 种语言</li>
   <li><strong>AI 表格：</strong>数据自由存取，与 AI 协同工作</li>
   <li><strong>AI 搜问：</strong>企业内部智能搜索和问答</li>
   <li><strong>智能硬件：</strong>DingTalk A1 PRO、挂耳式 A1 等 AI 硬件生态</li>
  </ul>
 </div>
 <div class="highlight-box">
 <p>协同理念：不只是 AI 在工作，人和 AI 之间也要高效协同</p>
 </div>
</div>

<!-- Slide15: Section4 -->'''

# 执行替换
new_content, count14 = re.subn(slide14_pattern, slide14_replacement, content, flags=re.DOTALL)
if count14 > 0:
    print(f"✅ Slide14 更新成功 (替换{count14}处)")
else:
    print("❌ Slide14 未找到匹配内容")

# 写回文件
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("\n📄 文件已更新完成")

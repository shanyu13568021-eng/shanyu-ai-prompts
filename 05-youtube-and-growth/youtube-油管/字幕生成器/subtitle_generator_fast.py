# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import re
from datetime import datetime
import os
import threading
import time
import sys

class FastSubtitleGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("快速字幕生成器 - 本地版（无需API）")
        self.root.geometry("1000x850")
        
        # 设置编码
        if sys.platform == 'win32':
            import locale
            try:
                locale.setlocale(locale.LC_ALL, 'zh_CN.UTF-8')
            except:
                pass
        
        # 初始化变量
        self.audio_file_path = None
        self.speed_factor = 1.0  # 音频播放速度
        self.mode = tk.StringVar(value="manual")  # manual or audio
        self.original_duration = 0  # 原始音频时长
        self.adjusted_duration = 0  # 调整后的音频时长
        self.delay_offset = 0  # 延迟补偿(毫秒)
        
        self.create_widgets()
        self.log("系统初始化完成 - 快速本地版")
        
    def create_widgets(self):
        # 创建主面板
        main_paned = ttk.PanedWindow(self.root, orient=tk.VERTICAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 上部分：主要功能区（添加滚动条）
        top_frame = ttk.Frame(main_paned)
        main_paned.add(top_frame, weight=3)
        
        # 创建Canvas和滚动条
        canvas = tk.Canvas(top_frame)
        scrollbar = ttk.Scrollbar(top_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # 下部分：日志区
        log_frame = ttk.LabelFrame(main_paned, text="实时日志")
        main_paned.add(log_frame, weight=1)
        
        # 日志文本框
        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, wrap=tk.WORD)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 在scrollable_frame中创建原有的界面
        self.create_main_interface(scrollable_frame)
        
    def create_main_interface(self, parent):
        # 主框架
        main_frame = ttk.Frame(parent, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 模式选择
        mode_frame = ttk.LabelFrame(main_frame, text="工作模式", padding="10")
        mode_frame.grid(row=0, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E))
        
        ttk.Radiobutton(mode_frame, text="手动模式（固定时长）", 
                       variable=self.mode, value="manual", 
                       command=self.on_mode_change).pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(mode_frame, text="音频同步模式（需要音频文件）", 
                       variable=self.mode, value="audio", 
                       command=self.on_mode_change).pack(side=tk.LEFT, padx=10)
        # 音频文件选择区域（初始隐藏）- 第1行
        self.audio_frame = ttk.LabelFrame(main_frame, text="音频文件设置", padding="10")
        self.audio_frame.grid(row=1, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E))
        self.audio_frame.grid_remove()  # 初始隐藏
        
        # 音频文件选择
        audio_file_frame = ttk.Frame(self.audio_frame)
        audio_file_frame.pack(fill=tk.X, pady=5)
        
        self.audio_label = ttk.Label(audio_file_frame, text="未选择音频文件")
        self.audio_label.pack(side=tk.LEFT, padx=5)
        ttk.Button(audio_file_frame, text="选择音频文件", 
                  command=self.select_audio_file).pack(side=tk.LEFT, padx=5)
        
        # 音频时长输入方式选择
        duration_method_frame = ttk.LabelFrame(self.audio_frame, text="时长设置方式", padding="5")
        duration_method_frame.pack(fill=tk.X, pady=5)
        
        self.duration_method = tk.StringVar(value="direct")
        ttk.Radiobutton(duration_method_frame, text="直接输入最终时长（推荐）", 
                       variable=self.duration_method, value="direct",
                       command=self.on_duration_method_change).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(duration_method_frame, text="通过原始时长和速度计算", 
                       variable=self.duration_method, value="calculate",
                       command=self.on_duration_method_change).pack(side=tk.LEFT, padx=5)
        
        # 直接输入时长（用于剪映等已知最终时长的情况）
        self.direct_duration_frame = ttk.Frame(self.audio_frame)
        self.direct_duration_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(self.direct_duration_frame, text="最终音频时长:").pack(side=tk.LEFT, padx=5)
        self.final_min_var = tk.StringVar(value="0")
        self.final_sec_var = tk.StringVar(value="0")
        self.final_ms_var = tk.StringVar(value="0")
        
        ttk.Entry(self.direct_duration_frame, textvariable=self.final_min_var, width=5).pack(side=tk.LEFT)
        ttk.Label(self.direct_duration_frame, text="分").pack(side=tk.LEFT)
        ttk.Entry(self.direct_duration_frame, textvariable=self.final_sec_var, width=5).pack(side=tk.LEFT, padx=5)
        ttk.Label(self.direct_duration_frame, text="秒").pack(side=tk.LEFT)
        ttk.Entry(self.direct_duration_frame, textvariable=self.final_ms_var, width=5).pack(side=tk.LEFT, padx=5)
        ttk.Label(self.direct_duration_frame, text="毫秒").pack(side=tk.LEFT)
        ttk.Button(self.direct_duration_frame, text="设置时长", command=self.set_direct_duration).pack(side=tk.LEFT, padx=10)
        
        # 原始时长和速度计算
        self.calc_duration_frame = ttk.Frame(self.audio_frame)
        self.calc_duration_frame.pack(fill=tk.X, pady=5)
        self.calc_duration_frame.pack_forget()  # 初始隐藏
        
        # 原始时长输入
        original_frame = ttk.Frame(self.calc_duration_frame)
        original_frame.pack(fill=tk.X)
        
        ttk.Label(original_frame, text="原始音频时长（分:秒）:").pack(side=tk.LEFT, padx=5)
        self.duration_min_var = tk.StringVar(value="0")
        self.duration_sec_var = tk.StringVar(value="0")
        
        ttk.Entry(original_frame, textvariable=self.duration_min_var, width=5).pack(side=tk.LEFT)
        ttk.Label(original_frame, text=":").pack(side=tk.LEFT)
        ttk.Entry(original_frame, textvariable=self.duration_sec_var, width=5).pack(side=tk.LEFT)
        ttk.Button(original_frame, text="设置原始时长", command=self.set_duration).pack(side=tk.LEFT, padx=10)
        
        # 音频时长和变速设置
        speed_frame = ttk.Frame(self.audio_frame)
        speed_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(speed_frame, text="原始时长:").pack(side=tk.LEFT, padx=5)
        self.original_duration_label = ttk.Label(speed_frame, text="0:00")
        self.original_duration_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(speed_frame, text="播放速度:").pack(side=tk.LEFT, padx=15)
        self.speed_var = tk.DoubleVar(value=1.0)
        self.speed_scale = ttk.Scale(speed_frame, from_=0.5, to=2.0, 
                                    orient=tk.HORIZONTAL, length=150,
                                    variable=self.speed_var,
                                    command=self.update_speed)
        self.speed_scale.pack(side=tk.LEFT, padx=5)
        
        self.speed_label = ttk.Label(speed_frame, text="1.0x")
        self.speed_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(speed_frame, text="调整后时长:").pack(side=tk.LEFT, padx=15)
        self.adjusted_duration_label = ttk.Label(speed_frame, text="0:00")
        self.adjusted_duration_label.pack(side=tk.LEFT, padx=5)
        
        # 输入文本区域
        ttk.Label(main_frame, text="输入英文文本:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.input_text = scrolledtext.ScrolledText(main_frame, width=80, height=10, wrap=tk.WORD)
        self.input_text.grid(row=3, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 设置区域
        settings_frame = ttk.LabelFrame(main_frame, text="设置", padding="10")
        settings_frame.grid(row=4, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        # 字幕格式选择
        ttk.Label(settings_frame, text="字幕格式:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.format_var = tk.StringVar(value="SRT")
        formats_frame = ttk.Frame(settings_frame)
        formats_frame.grid(row=0, column=1, columnspan=2, sticky=tk.W)
        ttk.Radiobutton(formats_frame, text="SRT", variable=self.format_var, value="SRT").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(formats_frame, text="LRC", variable=self.format_var, value="LRC").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(formats_frame, text="ASS", variable=self.format_var, value="ASS").pack(side=tk.LEFT, padx=5)
        
        # 延迟补偿
        delay_frame = ttk.LabelFrame(settings_frame, text="延迟补偿 (用于调整字幕同步)", padding="5")
        delay_frame.grid(row=3, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E))

        # 预设选项
        ttk.Label(delay_frame, text="预设:").pack(side=tk.LEFT, padx=5)
        self.preset_var = tk.StringVar(value="自定义")
        preset_combo = ttk.Combobox(delay_frame, textvariable=self.preset_var, 
                                   values=["自定义", "剪映 (-200ms)", "PR (-150ms)", "AE (+100ms)"], 
                                   width=15, state="readonly")
        preset_combo.pack(side=tk.LEFT, padx=5)
        preset_combo.bind('<<ComboboxSelected>>', self.on_preset_change)
        
        ttk.Label(delay_frame, text="延迟(毫秒):").pack(side=tk.LEFT, padx=10)
        self.delay_var = tk.IntVar(value=0)
        self.delay_entry = ttk.Entry(delay_frame, textvariable=self.delay_var, width=10)
        self.delay_entry.pack(side=tk.LEFT)
        
        ttk.Label(delay_frame, text="(负值=提前, 正值=延后)").pack(side=tk.LEFT, padx=5)
        
        # 手动模式设置
        self.manual_settings_frame = ttk.Frame(settings_frame)
        self.manual_settings_frame.grid(row=1, column=0, columnspan=3, pady=5, sticky=tk.W)
        
        ttk.Label(self.manual_settings_frame, text="每句时长(秒):").pack(side=tk.LEFT, padx=5)
        self.duration_var = tk.StringVar(value="3")
        ttk.Entry(self.manual_settings_frame, textvariable=self.duration_var, width=10).pack(side=tk.LEFT)
        
        # 分割方式设置
        split_frame = ttk.LabelFrame(settings_frame, text="文本分割方式", padding="5")
        split_frame.grid(row=2, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E))
        
        self.split_method = tk.StringVar(value="smart")
        ttk.Radiobutton(split_frame, text="智能分割（按句号、问号、感叹号）", 
                       variable=self.split_method, value="smart").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(split_frame, text="按单词数分割", 
                       variable=self.split_method, value="words").pack(side=tk.LEFT, padx=5)
        
        # 单词数设置
        self.words_per_line_var = tk.StringVar(value="10")
        ttk.Label(split_frame, text="每行单词数:").pack(side=tk.LEFT, padx=10)
        ttk.Entry(split_frame, textvariable=self.words_per_line_var, width=5).pack(side=tk.LEFT)
        
        # 按钮区域和进度条
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=5, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        # 按钮
        button_frame = ttk.Frame(control_frame)
        button_frame.pack(side=tk.TOP, fill=tk.X)
        
        self.generate_btn = ttk.Button(button_frame, text="生成字幕（快速）", command=self.generate_subtitle)
        self.generate_btn.pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="保存文件", command=self.save_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="清空", command=self.clear_all).pack(side=tk.LEFT, padx=5)
        
        # 进度条
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(control_frame, variable=self.progress_var, 
                                          maximum=100, length=400)
        self.progress_bar.pack(side=tk.TOP, fill=tk.X, pady=5)
        
        # 输出文本区域
        ttk.Label(main_frame, text="生成的字幕:").grid(row=6, column=0, sticky=tk.W, pady=5)
        self.output_text = scrolledtext.ScrolledText(main_frame, width=80, height=8, wrap=tk.WORD)
        self.output_text.grid(row=7, column=0, columnspan=3, pady=5, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 状态栏
        self.status_var = tk.StringVar(value="准备就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # 配置网格权重
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=2)
        main_frame.rowconfigure(7, weight=1)
    
    def log(self, message):
        """写入日志"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_message = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_message)
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def on_duration_method_change(self):
        """切换时长设置方式"""
        if self.duration_method.get() == "direct":
            self.direct_duration_frame.pack(fill=tk.X, pady=5)
            self.calc_duration_frame.pack_forget()
            self.log("切换到直接输入最终时长模式")
        else:
            self.direct_duration_frame.pack_forget()
            self.calc_duration_frame.pack(fill=tk.X, pady=5)
            self.log("切换到通过原始时长和速度计算模式")
    
    def set_direct_duration(self):
        """直接设置最终音频时长"""
        try:
            minutes = int(self.final_min_var.get())
            seconds = int(self.final_sec_var.get())
            milliseconds = int(self.final_ms_var.get())
            
            # 转换为总秒数
            self.adjusted_duration = minutes * 60 + seconds + milliseconds / 1000.0
            
            # 显示格式化的时长
            display_min = int(self.adjusted_duration // 60)
            display_sec = int(self.adjusted_duration % 60)
            display_ms = int((self.adjusted_duration % 1) * 1000)
            
            self.adjusted_duration_label.config(text=f"{display_min}:{display_sec:02d}.{display_ms:03d}")
            self.log(f"直接设置最终时长: {display_min}:{display_sec:02d}.{display_ms:03d}")
            
            # 如果有原始时长，计算并显示实际速度
            if self.original_duration > 0:
                actual_speed = self.original_duration / self.adjusted_duration
                self.log(f"实际速度为: {actual_speed:.3f}x")
                
        except ValueError:
            messagebox.showwarning("警告", "请输入有效的时长!")
    
    def set_duration(self):
        """手动设置音频时长"""
        try:
            minutes = int(self.duration_min_var.get())
            seconds = int(self.duration_sec_var.get())
            self.original_duration = minutes * 60 + seconds
            self.original_duration_label.config(text=f"{minutes}:{seconds:02d}")
            self.update_speed(self.speed_var.get())
            self.log(f"手动设置音频时长: {minutes}:{seconds:02d}")
        except ValueError:
            messagebox.showwarning("警告", "请输入有效的时长!")
    
    def update_speed(self, value):
        """更新音频播放速度"""
        self.speed_factor = float(value)
        self.speed_label.config(text=f"{self.speed_factor:.1f}x")
        
        if self.original_duration > 0:
            self.adjusted_duration = self.original_duration / self.speed_factor
            adjusted_min = int(self.adjusted_duration // 60)
            adjusted_sec = int(self.adjusted_duration % 60)
            self.adjusted_duration_label.config(text=f"{adjusted_min}:{adjusted_sec:02d}")
        self.log(f"速度调整为 {self.speed_factor:.1f}x，调整后时长: {adjusted_min}:{adjusted_sec:02d}")
    
    def on_preset_change(self, event=None):
        """处理预设选项变化"""
        preset = self.preset_var.get()
        if preset == "剪映 (-200ms)":
            self.delay_var.set(-200)
            self.log("已选择剪映预设：-200ms")
        elif preset == "PR (-150ms)":
            self.delay_var.set(-150)
            self.log("已选择PR预设：-150ms")
        elif preset == "AE (+100ms)":
            self.delay_var.set(100)
            self.log("已选择AE预设：+100ms")
        # 自定义时不修改值
    
    def on_mode_change(self):
        """切换模式时的处理"""
        if self.mode.get() == "manual":
            self.audio_frame.grid_remove()
            self.manual_settings_frame.grid()
            self.log("切换到手动模式")
        else:
            self.audio_frame.grid()
            self.manual_settings_frame.grid_remove()
            self.log("切换到音频同步模式")
    
    def select_audio_file(self):
        """选择音频文件"""
        file_path = filedialog.askopenfilename(
            title="选择音频文件",
            filetypes=[
                ("音频文件", "*.mp3 *.wav *.m4a *.aac *.ogg *.flac"),
                ("所有文件", "*.*")
            ]
        )
        
        if file_path:
            self.audio_file_path = file_path
            self.audio_label.config(text=f"已选择: {os.path.basename(file_path)}")
            self.status_var.set(f"已加载音频文件: {os.path.basename(file_path)}")
            self.log(f"加载音频文件: {os.path.basename(file_path)}")
            self.log("请手动输入音频时长（分:秒）")
    
    def generate_subtitle(self):
        """生成字幕的主函数"""
        input_text = self.input_text.get("1.0", tk.END).strip()
        if not input_text:
            messagebox.showwarning("警告", "请输入英文文本!")
            return
        
        if self.mode.get() == "audio" and self.adjusted_duration == 0:
            messagebox.showwarning("警告", "请先设置音频时长!")
            return
        
        self.log("开始生成字幕（快速本地处理）...")
        self.progress_var.set(0)
        
        # 在线程中执行，避免界面卡顿
        thread = threading.Thread(target=self._generate_subtitle_thread, args=(input_text,))
        thread.daemon = True
        thread.start()
    
    def _generate_subtitle_thread(self, input_text):
        """在线程中生成字幕"""
        self.generate_btn.config(state='disabled')
        self.status_var.set("正在生成字幕...")
        
        try:
            # 步骤1: 本地文本分割
            self.log("步骤1: 本地文本分割...")
            self.progress_var.set(30)
            sentences = self.split_text_locally(input_text)
            self.log(f"文本分割完成，共 {len(sentences)} 个句子")
            self.progress_var.set(60)
            
            # 步骤2: 生成字幕
            if self.mode.get() == "manual":
                self.log("步骤2: 生成固定时长字幕...")
                subtitle_content = self.generate_manual_subtitle(sentences)
            else:
                self.log("步骤2: 生成音频同步字幕...")
                subtitle_content = self.generate_audio_synced_subtitle(sentences)
            
            self.progress_var.set(90)
            
            # 步骤3: 更新输出
            self.log("步骤3: 更新输出...")
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", subtitle_content)
            
            self.progress_var.set(100)
            self.status_var.set("字幕生成成功!")
            self.log("字幕生成成功!")
            
        except Exception as e:
            error_msg = f"生成字幕时出错: {str(e)}"
            self.log(f"错误: {error_msg}")
            messagebox.showerror("错误", error_msg)
            self.status_var.set("生成失败")
            self.progress_var.set(0)
        finally:
            self.generate_btn.config(state='normal')
    
    def split_text_locally(self, text):
        """本地文本分割"""
        if self.split_method.get() == "smart":
            # 智能分割：按句号、问号、感叹号分割
            # 先处理缩写中的点号
            text = re.sub(r'\b([A-Z])\. ', r'\1@ ', text)  # 临时替换缩写中的点
            
            # 按句子分割
            sentences = re.split(r'(?<=[.!?])\s+', text)
            
            # 还原缩写中的点
            sentences = [s.replace('@', '.') for s in sentences if s.strip()]
            
            # 进一步处理过长的句子
            final_sentences = []
            for sentence in sentences:
                words = sentence.split()
                if len(words) > 20:  # 如果句子超过20个单词
                    # 尝试在逗号处分割
                    parts = sentence.split(',')
                    if len(parts) > 1:
                        for part in parts:
                            if part.strip():
                                final_sentences.append(part.strip())
                    else:
                        # 强制按单词数分割
                        for i in range(0, len(words), 15):
                            chunk = ' '.join(words[i:i+15])
                            if chunk:
                                final_sentences.append(chunk)
                else:
                    final_sentences.append(sentence)
        else:
            # 按单词数分割
            words_per_line = int(self.words_per_line_var.get())
            words = text.split()
            final_sentences = []
            
            for i in range(0, len(words), words_per_line):
                chunk = ' '.join(words[i:i+words_per_line])
                if chunk:
                    final_sentences.append(chunk)
        
        # 清理句子
        final_sentences = [s.strip() for s in final_sentences if s.strip()]
        
        return final_sentences
    
    def generate_manual_subtitle(self, sentences):
        """生成固定时长的字幕"""
        duration = float(self.duration_var.get())
        subtitle_format = self.format_var.get()
        
        self.log(f"每句时长: {duration} 秒")
        
        # 生成时间戳
        timings = [(i * duration, (i + 1) * duration) for i in range(len(sentences))]
        
        # 应用延迟补偿
        delay_seconds = self.delay_var.get() / 1000.0  # 将毫秒转换为秒
        if delay_seconds != 0:
            timings = [(start + delay_seconds, end + delay_seconds) for start, end in timings]
            self.log(f"已应用延迟补偿: {self.delay_var.get()}ms")
        
        if subtitle_format == "SRT":
            return self.generate_srt(sentences, timings)
        elif subtitle_format == "LRC":
            return self.generate_lrc(sentences, [t[0] for t in timings])
        else:  # ASS
            return self.generate_ass(sentences, timings)
    
    def generate_audio_synced_subtitle(self, sentences):
        """生成与音频同步的字幕"""
        # 使用本地算法分配时间
        timings = self.distribute_time_locally(sentences)
        
        subtitle_format = self.format_var.get()
        
        if subtitle_format == "SRT":
            return self.generate_srt(sentences, timings)
        elif subtitle_format == "LRC":
            return self.generate_lrc(sentences, [t[0] for t in timings])
        else:  # ASS
            return self.generate_ass(sentences, timings)
    
    def distribute_time_locally(self, sentences):
        """本地算法分配时间"""
        total_duration = self.adjusted_duration if self.adjusted_duration > 0 else len(sentences) * 3
        
        # 计算每个句子的权重（基于单词数）
        word_counts = [len(s.split()) for s in sentences]
        total_words = sum(word_counts)
        
        if total_words == 0:
            # 均匀分布
            duration_per_sentence = total_duration / len(sentences)
            timings = []
            current_time = 0
            for _ in sentences:
                timings.append((current_time, current_time + duration_per_sentence))
                current_time += duration_per_sentence
        else:
            # 按单词数比例分配时间
            timings = []
            current_time = 0
            
            for i, sentence in enumerate(sentences):
                # 计算这个句子应该占用的时间
                word_ratio = word_counts[i] / total_words
                sentence_duration = total_duration * word_ratio
                
                # 设置最小和最大时长限制
                min_duration = 1.0  # 最少1秒
                max_duration = 10.0  # 最多10秒
                sentence_duration = max(min_duration, min(sentence_duration, max_duration))
                
                end_time = current_time + sentence_duration
                
                # 确保不超过总时长
                if i == len(sentences) - 1:  # 最后一句
                    end_time = min(end_time, total_duration)
                
                timings.append((current_time, end_time))
                current_time = end_time
        
        # 应用延迟补偿
        delay_seconds = self.delay_var.get() / 1000.0  # 将毫秒转换为秒
        if delay_seconds != 0:
            timings = [(start + delay_seconds, end + delay_seconds) for start, end in timings]
            self.log(f"已应用延迟补偿: {self.delay_var.get()}ms")
        
        self.log(f"时间分配完成，使用单词数比例算法")
        
        return timings
    
    def generate_srt(self, sentences, timings):
        """生成SRT格式字幕"""
        srt_content = ""
        
        for i, (sentence, (start, end)) in enumerate(zip(sentences, timings), 1):
            start_time = self.format_srt_time(start)
            end_time = self.format_srt_time(end)
            
            srt_content += f"{i}\n"
            srt_content += f"{start_time} --> {end_time}\n"
            srt_content += f"{sentence}\n\n"
        
        return srt_content
    
    def format_srt_time(self, seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
    
    def generate_lrc(self, sentences, start_times):
        """生成LRC格式字幕"""
        lrc_content = "[ti:Generated Subtitle]\n[ar:Subtitle Generator]\n[by:Fast Local Version]\n\n"
        
        for sentence, start_time in zip(sentences, start_times):
            minutes = int(start_time // 60)
            seconds = start_time % 60
            lrc_content += f"[{minutes:02d}:{seconds:05.2f}]{sentence}\n"
        
        return lrc_content
    
    def generate_ass(self, sentences, timings):
        """生成ASS格式字幕"""
        ass_content = """[Script Info]
Title: Generated Subtitle
ScriptType: v4.00+
Collisions: Normal
PlayDepth: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,20,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,10,10,10,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
        
        for sentence, (start, end) in zip(sentences, timings):
            start_time = self.format_ass_time(start)
            end_time = self.format_ass_time(end)
            ass_content += f"Dialogue: 0,{start_time},{end_time},Default,,0,0,0,,{sentence}\n"
        
        return ass_content
    
    def format_ass_time(self, seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        centis = int((seconds % 1) * 100)
        return f"{hours}:{minutes:02d}:{secs:02d}.{centis:02d}"
    
    def save_file(self):
        """保存字幕文件"""
        subtitle_content = self.output_text.get("1.0", tk.END).strip()
        if not subtitle_content:
            messagebox.showwarning("警告", "没有字幕内容可以保存!")
            return
        
        subtitle_format = self.format_var.get()
        file_extension = subtitle_format.lower()
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=f".{file_extension}",
            filetypes=[(f"{subtitle_format} files", f"*.{file_extension}"), ("All files", "*.*")],
            initialfile=f"subtitle_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{file_extension}"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(subtitle_content)
                messagebox.showinfo("成功", f"字幕文件已保存到:\n{file_path}")
                self.status_var.set(f"已保存到: {os.path.basename(file_path)}")
                self.log(f"字幕文件已保存: {file_path}")
            except Exception as e:
                error_msg = f"保存文件时出错: {str(e)}"
                self.log(f"错误: {error_msg}")
                messagebox.showerror("错误", error_msg)
    
    def clear_all(self):
        """清空所有内容"""
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.log_text.delete("1.0", tk.END)
        self.audio_file_path = None
        self.audio_label.config(text="未选择音频文件")
        self.original_duration = 0
        self.adjusted_duration = 0
        self.original_duration_label.config(text="0:00")
        self.adjusted_duration_label.config(text="0:00")
        self.duration_min_var.set("0")
        self.duration_sec_var.set("0")
        self.final_min_var.set("0")
        self.final_sec_var.set("0")
        self.final_ms_var.set("0")
        self.speed_scale.set(1.0)
        self.progress_var.set(0)
        self.status_var.set("准备就绪")
        self.log("已清空所有内容")

if __name__ == "__main__":
    root = tk.Tk()
    app = FastSubtitleGenerator(root)
    root.mainloop()

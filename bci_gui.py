import random
import tkinter as tk
from tkinter import ttk, messagebox

# ==========================================
# 1. الأساسيات وهياكل البيانات المدمجة
# ==========================================

# Tuple: ثوابت نطاقات الترددات العصبية الشائعة (الاسم، الحد الأدنى، الحد الأقصى بالهرتز)
FREQ_BANDS = (
    ("Delta", 0.5, 4.0),
    ("Theta", 4.0, 8.0),
    ("Alpha", 8.0, 13.0),
    ("Beta", 13.0, 30.0),
)

# Set: مجموعة الأوامر العصبية المعتمدة لمنع الأوامر غير المعروفة
VALID_BRAIN_COMMANDS = {"FOCUS_ON", "RELAX_OFF", "BOOST_SPEED", "STOP_ALL"}

# Dictionary: ربط كل أمر عصبي بقيمة الإشارة المطلوبة والأجهزة المستهدفة
COMMAND_CONFIG = {
    "FOCUS_ON": {
        "target_power": 82.0,
        "devices": ["مصباح الغرفة الذكي", "مروحة المكتب العصبية"],
        "action": "ON",
        "description": "إشارة تركيز عالية لتشغيل الأجهزة"
    },
    "RELAX_OFF": {
        "target_power": 25.0,
        "devices": ["مصباح الغرفة الذكي", "مروحة المكتب العصبية"],
        "action": "OFF",
        "description": "إشارة استرخاء لإيقاف تشغيل الأجهزة"
    },
    "BOOST_SPEED": {
        "target_power": 91.5,
        "devices": ["مروحة المكتب العصبية"],
        "action": "BOOST",
        "description": "إشارة تحفيز لرفع سرعة المروحة"
    },
    "STOP_ALL": {
        "target_power": 10.0,
        "devices": ["مصباح الغرفة الذكي", "مروحة المكتب العصبية"],
        "action": "OFF",
        "description": "إيقاف فوري لجميع الأجهزة"
    }
}

# ==========================================
# 2. البرمجة الكائنية (OOP) وأنواع الوراثة
# ==========================================

# --- أ) وراثة فردية (Single Inheritance): SignalSource -> EEGSignalProcessor ---
class SignalSource:
    """الكلاس الأساسي لمصدر الإشارة الحيوية"""
    def __init__(self, channel_name="Fp1-EEG", sampling_rate=256):
        self.channel_name = channel_name
        self.sampling_rate = sampling_rate

    def read_raw_wave(self, command_key=None):
        """توليد قيمة إشارة عصبية (إما بناءً على أمر مختار أو عشوائية)"""
        if command_key and command_key in COMMAND_CONFIG:
            base_val = COMMAND_CONFIG[command_key]["target_power"]
            noise = random.uniform(-3.5, 3.5)
            return round(max(0.0, min(100.0, base_val + noise)), 2)
        return round(random.uniform(5.0, 98.0), 2)

class EEGSignalProcessor(SignalSource):
    """وراثة فردية: يرث من SignalSource ويضيف معالجة وتصنيف الإشارة"""
    def __init__(self, channel_name="Fp1-EEG", sampling_rate=256, threshold=60.0):
        super().__init__(channel_name, sampling_rate)
        self.threshold = threshold
        self.signal_history = []  # List لتخزين سجل قراءات الإشارات

    def classify_signal(self, amplitude, selected_command=None):
        """تحويل سعة الإشارة العصبية إلى أمر تحكم"""
        self.signal_history.append(amplitude)

        if selected_command in VALID_BRAIN_COMMANDS:
            return selected_command

        # تصنيف تلقائي في حال التوليد العشوائي بدون اختيار أمر محدد
        if amplitude >= 85.0:
            return "BOOST_SPEED"
        elif amplitude >= self.threshold:
            return "FOCUS_ON"
        elif amplitude <= 20.0:
            return "STOP_ALL"
        else:
            return "RELAX_OFF"

# --- ب) وراثة متتالية (Multilevel) وهرمية (Hierarchical) ---
class SmartDevice:
    """المستوى الأول: أي جهاز ذكي أساسي"""
    def __init__(self, name):
        self.name = name
        self.is_on = False

    def get_status_text(self):
        return "يعمل" if self.is_on else "متوقف"

class ControllableDevice(SmartDevice):
    """المستوى الثاني (وراثة متتالية من SmartDevice): جهاز قابل للتحكم بالأوامر"""
    def __init__(self, name, power_level=0):
        super().__init__(name)
        self.power_level = power_level  # من 0 إلى 100

    def execute_command(self, action):
        if action == "ON":
            self.is_on = True
            self.power_level = max(self.power_level, 75)
            return f"تم تشغيل {self.name} - القدرة {self.power_level} بالمئة"
        elif action == "OFF":
            self.is_on = False
            self.power_level = 0
            return f"تم إيقاف {self.name}"
        elif action == "BOOST":
            self.is_on = True
            self.power_level = min(100, self.power_level + 25)
            return f"تم رفع مستوى {self.name} إلى {self.power_level} بالمئة"
        return f"أمر غير معروف للجهاز {self.name}"

# وراثة هرمية (Hierarchical): كلاسان يرثان من ControllableDevice
class SmartLamp(ControllableDevice):
    """جهاز مصباح ذكي يرث من ControllableDevice"""
    def __init__(self, name="مصباح الغرفة الذكي", brightness=80):
        super().__init__(name, power_level=brightness)
        self.brightness = brightness

    def execute_command(self, action):
        if action == "ON":
            self.is_on = True
            self.brightness = 85
            self.power_level = self.brightness
            return f"{self.name}: مضاء - السطوع {self.brightness} بالمئة"
        elif action == "OFF":
            self.is_on = False
            self.brightness = 0
            self.power_level = 0
            return f"{self.name}: مطفأ"
        elif action == "BOOST":
            self.is_on = True
            self.brightness = 100
            self.power_level = 100
            return f"{self.name}: أقصى سطوع - 100 بالمئة"
        return super().execute_command(action)

class SmartFan(ControllableDevice):
    """جهاز مروحة ذكية يرث من ControllableDevice"""
    def __init__(self, name="مروحة المكتب العصبية", speed=1):
        super().__init__(name, power_level=speed * 25)
        self.speed = speed  # 0..4

    def execute_command(self, action):
        if action == "ON":
            self.is_on = True
            self.speed = 2
            self.power_level = self.speed * 25
            return f"{self.name}: تعمل - السرعة {self.speed}"
        elif action == "OFF":
            self.is_on = False
            self.speed = 0
            self.power_level = 0
            return f"{self.name}: متوقفة"
        elif action == "BOOST":
            self.is_on = True
            self.speed = min(4, self.speed + 1)
            self.power_level = self.speed * 25
            return f"{self.name}: تمت زيادة السرعة إلى {self.speed}"
        return super().execute_command(action)

# --- ج) وراثة متعددة (Multiple Inheritance) ---
class NeuralAwareMixin:
    """كلاس مساعد يضيف حساسية للاستجابة للإشارات العصبية"""
    def format_neural_tag(self, amplitude):
        return f"بقوة إشارة {amplitude} ميكروفولت"

class NeuralSmartFan(SmartFan, NeuralAwareMixin):
    """وراثة متعددة: تجمع بين خصائص SmartFan و NeuralAwareMixin"""
    def trigger_by_brain(self, action, amplitude):
        base_msg = self.execute_command(action)
        tag = self.format_neural_tag(amplitude)
        return f"{base_msg} - {tag}"

# ==========================================
# 3. وحدة التحكم الرئيسية (BCI Controller)
# ==========================================

class BCIController:
    """يدير ربط الإشارة العصبية بالأجهزة وتسجيل العمليات"""
    def __init__(self):
        self.processor = EEGSignalProcessor(channel_name="C3-C4 EEG", threshold=60.0)
        self.lamp = SmartLamp("مصباح الغرفة الذكي")
        self.fan = NeuralSmartFan("مروحة المكتب العصبية")

        # Dictionary لتخزين كائنات الأجهزة بسهولة
        self.devices_map = {
            self.lamp.name: self.lamp,
            self.fan.name: self.fan
        }
        self.activity_log = []  # List لتسجيل سجل الأحداث

    def process_and_control(self, selected_command=None):
        amplitude = self.processor.read_raw_wave(selected_command)
        command = self.processor.classify_signal(amplitude, selected_command)
        info = COMMAND_CONFIG[command]

        results = []
        for device_name in info["devices"]:
            device = self.devices_map[device_name]
            if isinstance(device, NeuralSmartFan):
                msg = device.trigger_by_brain(info["action"], amplitude)
            else:
                msg = device.execute_command(info["action"])
            results.append(msg)

        log_entry = f"الأمر: {command} | الإشارة: {amplitude} ميكروفولت | " + " - ".join(results)
        self.activity_log.append(log_entry)

        return {
            "amplitude": amplitude,
            "command": command,
            "description": info["description"],
            "results": results,
            "log_entry": log_entry
        }

# ==========================================
# 4. الواجهة الرسومية (GUI - Tkinter)
# ==========================================

class BCIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("نظام Brain-Computer Interface للتحكم بالأجهزة")
        self.root.geometry("780x580")
        self.root.configure(bg="#f4f6f9")

        self.controller = BCIController()
        self._build_ui()
        self._refresh_device_cards()

    def _build_ui(self):
        # العنوان الرئيسي
        title_label = tk.Label(
            self.root,
            text="نظام BCI للتحكم بالأجهزة عبر الإشارات العصبية",
            font=("Arial", 16, "bold"),
            bg="#1e293b",
            fg="white",
            pady=12
        )
        title_label.pack(fill="x")

        # إطار التحكم بالإشارة العصبية
        control_frame = tk.LabelFrame(
            self.root,
            text="محاكاة واستقبال الإشارة العصبية EEG",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            padx=12,
            pady=10
        )
        control_frame.pack(fill="x", padx=14, pady=10)

        tk.Label(
            control_frame,
            text="اختر نمط الإشارة العصبية أو اتركه تلقائي عشوائي:",
            font=("Arial", 10),
            bg="#ffffff"
        ).grid(row=0, column=0, sticky="w", padx=5, pady=5)

        self.command_var = tk.StringVar(value="AUTO_RANDOM")
        options = ["AUTO_RANDOM"] + sorted(list(VALID_BRAIN_COMMANDS))
        self.combo = ttk.Combobox(
            control_frame,
            textvariable=self.command_var,
            values=options,
            state="readonly",
            width=22
        )
        self.combo.grid(row=0, column=1, padx=5, pady=5)

        send_btn = tk.Button(
            control_frame,
            text="إرسال إشارة عصبية وتنفيذ التحكم",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.on_send_signal
        )
        send_btn.grid(row=0, column=2, padx=10, pady=5)

        clear_btn = tk.Button(
            control_frame,
            text="مسح السجل",
            font=("Arial", 10),
            bg="#e2e8f0",
            fg="#0f172a",
            padx=10,
            pady=6,
            command=self.on_clear_log
        )
        clear_btn.grid(row=0, column=3, padx=5, pady=5)

        # عرض حالة الإشارة والأمر الحالي
        status_frame = tk.Frame(control_frame, bg="#f8fafc", pady=8, padx=8)
        status_frame.grid(row=1, column=0, columnspan=4, sticky="ew", pady=(8, 2))

        self.signal_lbl = tk.Label(
            status_frame,
            text="قيمة الإشارة الحالية: غير متوفرة",
            font=("Arial", 11, "bold"),
            bg="#f8fafc",
            fg="#0f172a"
        )
        self.signal_lbl.pack(side="left", padx=10)

        self.cmd_lbl = tk.Label(
            status_frame,
            text="الأمر المصنف: غير متوفر",
            font=("Arial", 11, "bold"),
            bg="#f8fafc",
            fg="#0284c7"
        )
        self.cmd_lbl.pack(side="left", padx=15)

        # إطار حالة الأجهزة الذكية
        devices_frame = tk.LabelFrame(
            self.root,
            text="حالة الأجهزة المتصلة بالنظام",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            padx=12,
            pady=10
        )
        devices_frame.pack(fill="x", padx=14, pady=6)

        self.lamp_status_lbl = tk.Label(
            devices_frame,
            text="",
            font=("Arial", 11),
            bg="#fef9c3",
            fg="#713f12",
            padx=12,
            pady=10,
            relief="groove",
            bd=1
        )
        self.lamp_status_lbl.pack(side="left", expand=True, fill="x", padx=6)

        self.fan_status_lbl = tk.Label(
            devices_frame,
            text="",
            font=("Arial", 11),
            bg="#e0f2fe",
            fg="#0c4a6e",
            padx=12,
            pady=10,
            relief="groove",
            bd=1
        )
        self.fan_status_lbl.pack(side="left", expand=True, fill="x", padx=6)

        # إطار سجل العمليات العصبية
        log_frame = tk.LabelFrame(
            self.root,
            text="سجل قراءات الإشارات وتنفيذ الأوامر",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            padx=12,
            pady=10
        )
        log_frame.pack(fill="both", expand=True, padx=14, pady=(6, 14))

        # ضبط المحاذاة لليمين لتسهيل قراءة النص العربي في سجل العمليات
        self.log_text = tk.Text(
            log_frame,
            height=11,
            font=("Arial", 11),
            bg="#0f172a",
            fg="#e2e8f0",
            padx=10,
            pady=8
        )
        self.log_text.tag_configure("rtl", justify="right")
        self.log_text.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.log_text.configure(yscrollcommand=scrollbar.set)

    def _refresh_device_cards(self):
        lamp = self.controller.lamp
        fan = self.controller.fan
        self.lamp_status_lbl.config(
            text=f"{lamp.name}\nالحالة: {lamp.get_status_text()} - السطوع: {lamp.brightness} بالمئة"
        )
        self.fan_status_lbl.config(
            text=f"{fan.name}\nالحالة: {fan.get_status_text()} - السرعة: {fan.speed} - القدرة: {fan.power_level} بالمئة"
        )

    def on_send_signal(self):
        chosen = self.command_var.get()
        selected_cmd = None if chosen == "AUTO_RANDOM" else chosen

        res = self.controller.process_and_control(selected_cmd)
        self.signal_lbl.config(text=f"قيمة الإشارة الحالية: {res['amplitude']} ميكروفولت")
        self.cmd_lbl.config(text=f"الأمر المصنف: {res['command']} - {res['description']}")

        self._refresh_device_cards()
        self.log_text.insert("end", res["log_entry"] + "\n", "rtl")
        self.log_text.see("end")

    def on_clear_log(self):
        self.log_text.delete("1.0", "end")
        self.controller.activity_log.clear()
        messagebox.showinfo("تم المسح", "تم مسح سجل العمليات بنجاح.")

if __name__ == "__main__":
    root = tk.Tk()
    app = BCIApp(root)
    root.mainloop()
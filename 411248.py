from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.checkbox import CheckBox
from kivy.uix.button import Button
from kivy.clock import Clock
from plyer import notification
from datetime import datetime

class DuoTaskApp(App):
    def build(self):
        # 設定介面直向排列
        self.main_layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # 1. 輸入區域
        input_area = BoxLayout(orientation='horizontal', size_hint_y=None, height=50)
        self.task_input = TextInput(hint_text="輸入每日任務...", multiline=False)
        add_btn = Button(text="設定任務", size_hint_x=0.3)
        add_btn.bind(on_press=self.add_task)
        input_area.add_widget(self.task_input)
        input_area.add_widget(add_btn)
        self.main_layout.add_widget(input_area)

        # 2. 任務顯示區域
        self.task_list_layout = BoxLayout(orientation='vertical', spacing=5)
        self.main_layout.add_widget(self.task_list_layout)

        # 儲存任務狀態的變數
        self.is_task_done = False 
        self.current_task_name = ""

        # 啟動核心計時器：每 60 秒檢查一次時間與狀態
        Clock.schedule_interval(self.check_time_and_notify, 1)

        return self.main_layout

    def add_task(self, instance):
        if self.task_input.text:
            self.task_list_layout.clear_widgets() # 範例先做單一任務
            self.current_task_name = self.task_input.text
            self.is_task_done = False
            
            # 建立任務行：名稱 + 方框(CheckBox)
            row = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
            task_label = Label(text=self.current_task_name, halign='left')
            check = CheckBox()
            check.bind(active=self.on_checkbox_active) # 綁定打勾事件
            
            row.add_widget(task_label)
            row.add_widget(check)
            self.task_list_layout.add_widget(row)
            self.task_input.text = ""

    def on_checkbox_active(self, checkbox, value):
        self.is_task_done = value
        if value:
            print("任務已完成，停止提醒")
        else:
            print("任務未完成，繼續監控")

    def check_time_and_notify(self, dt):
        # 如果任務已經打勾完成，直接跳過不通知
        if self.is_task_done:
            return

        now = datetime.now()
        current_hour = now.hour
        current_minute = now.minute

        # 邏輯 A：晚上十點 (22:00) 後，每 10 分鐘跳一次
        if current_hour >= 22 or current_hour < 6: # 晚上十點到早上六點
            if current_minute % 10 == 0:
                self.send_notice("深夜警告！", "晚上十點了還不練習？小心被刀捅！")

        # 邏輯 B：白天期間，每個整點 (00分) 跳一次
        else:
            if current_minute == 0:
                self.send_notice("整點提醒", f"現在是 {current_hour} 點，該去完成「{self.current_task_name}」了！")

    def send_notice(self, title, msg):
        notification.notify(
            title=title,
            message=msg,
            app_name="DuoReminder",
            timeout=10
        )

if __name__ == '__main__':
    DuoTaskApp().run()

if __name__ == '__main__':
    TaskApp().run()
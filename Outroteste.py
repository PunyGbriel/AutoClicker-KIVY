import pyautogui
import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window



class Autoclicker(App):

    def build(self):
        self.running = False
        self.event = None
        Window.bind(on_key_down=self.key)
        layout = BoxLayout(orientation='horizontal')
        label = Label(text='AutoClicker',
                      size_hint=(.2,.2))
        botao = Button(text='START',
                       size_hint=(.50,.50))
        botao.bind(on_press=self.on_press_botao)

        botao2 = Button(text='PARAR / PRESSIONE P',
                        size_hint=(.50,.50))
        botao2.bind(on_press=self.on_press_botao2)
        layout.add_widget(label)
        layout.add_widget(botao)
        layout.add_widget(botao2)
        return layout

    def on_press_botao(self,instance):
        if self.running == False:
            self.running = True
            Clock.schedule_interval(self.autoclick, 0.01)
            print('2')

    def autoclick(self, dt):
        if self.running:
            pyautogui.click()

    def on_press_botao2(self, instance):
        self.running = False
        print('Parado')

    def key(self, window, key, scancode, codepoint, modifiers):
        if codepoint == 'p':
            self.on_press_botao2(None)
            print('Parado')

if __name__== '__main__':
    app = Autoclicker()
    app.run()
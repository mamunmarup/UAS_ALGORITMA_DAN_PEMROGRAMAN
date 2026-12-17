"""Tampilan terminal untuk Android: menjalankan matriks.py dan kasir.py."""
import builtins
import queue
import threading

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.metrics import dp, sp

import kasir
import matriks

masukan = queue.Queue()


class Terminal(App):
    def build(self):
        Window.softinput_mode = "below_target"
        self.baris = []
        layar = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(6))

        self.gulung = ScrollView(do_scroll_x=True)
        self.teks = Label(font_name="RobotoMono-Regular", font_size=sp(11),
                          size_hint=(None, None), halign="left", valign="top")
        self.teks.bind(texture_size=lambda w, s: setattr(w, "size", s))
        self.gulung.add_widget(self.teks)
        layar.add_widget(self.gulung)

        bawah = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
        self.kotak = TextInput(multiline=False, font_size=sp(16),
                               text_validate_unfocus=False)
        self.kotak.bind(on_text_validate=self.kirim)
        tombol = Button(text="Kirim", size_hint_x=None, width=dp(80))
        tombol.bind(on_release=self.kirim)
        bawah.add_widget(self.kotak)
        bawah.add_widget(tombol)
        layar.add_widget(bawah)

        threading.Thread(target=self.jalankan, daemon=True).start()
        return layar

    def kirim(self, *_):
        isi, self.kotak.text = self.kotak.text, ""
        self.cetak(isi)
        masukan.put(isi)

    def cetak(self, *nilai, sep=" ", end="\n"):
        pesan = sep.join(str(n) for n in nilai) + end
        Clock.schedule_once(lambda _: self.perbarui(pesan))

    def perbarui(self, pesan):
        gabung = "".join(self.baris) + pesan
        self.baris = gabung.splitlines(keepends=True)[-200:]
        self.teks.text = "".join(self.baris)
        Clock.schedule_once(lambda _: setattr(self.gulung, "scroll_y", 0), 0.1)

    def baca(self, pesan=""):
        self.cetak(pesan, end="")
        return masukan.get()

    def jalankan(self):
        builtins.print, builtins.input = self.cetak, self.baca
        while True:
            print("\n===== UAS ALGORITMA DASAR =====")
            print("1. Analisis Matriks (Soal 1)")
            print("2. Sistem Kasir (Soal 2)")
            pilihan = input("Pilih program [1-2]: ").strip()
            if pilihan == "1":
                matriks.main()
            elif pilihan == "2":
                kasir.main()
            else:
                print("Masukkan 1 atau 2.")


if __name__ == "__main__":
    Terminal().run()

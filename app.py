import customtkinter as ctk
import tkinter as tk
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

kuyruk = ctrl.Antecedent(np.arange(0, 51, 1), 'Kuyruk Uzunlugu (Araç)')
bekleme = ctrl.Antecedent(np.arange(0, 121, 1), 'Bekleme Suresi (sn)')
karsi_yogunluk = ctrl.Antecedent(np.arange(0, 101, 1), 'Karsi Yol Yogunlugu (%)')
yesil_isik = ctrl.Consequent(np.arange(10, 91, 1), 'Yesil Isik Suresi (sn)')

kuyruk.automf(3, names=['Az', 'Orta', 'Cok'])
bekleme.automf(3, names=['Kisa', 'Orta', 'Uzun'])
karsi_yogunluk.automf(3, names=['Dusuk', 'Normal', 'Yuksek'])

yesil_isik['Kisa'] = fuzz.trimf(yesil_isik.universe, [10, 10, 40])
yesil_isik['Orta'] = fuzz.trimf(yesil_isik.universe, [30, 50, 70])
yesil_isik['Uzun'] = fuzz.trimf(yesil_isik.universe, [60, 90, 90])

rules = [
    ctrl.Rule(kuyruk['Az'] & bekleme['Kisa'] & karsi_yogunluk['Dusuk'], yesil_isik['Kisa']),
    ctrl.Rule(kuyruk['Az'] & bekleme['Kisa'] & karsi_yogunluk['Normal'], yesil_isik['Kisa']),
    ctrl.Rule(kuyruk['Az'] & bekleme['Kisa'] & karsi_yogunluk['Yuksek'], yesil_isik['Kisa']),
    ctrl.Rule(kuyruk['Az'] & bekleme['Orta'] & karsi_yogunluk['Dusuk'], yesil_isik['Orta']),
    ctrl.Rule(kuyruk['Az'] & bekleme['Orta'] & karsi_yogunluk['Yuksek'], yesil_isik['Kisa']),
    ctrl.Rule(kuyruk['Orta'] & bekleme['Kisa'] & karsi_yogunluk['Dusuk'], yesil_isik['Orta']),
    ctrl.Rule(kuyruk['Orta'] & bekleme['Kisa'] & karsi_yogunluk['Yuksek'], yesil_isik['Kisa']),
    ctrl.Rule(kuyruk['Orta'] & bekleme['Orta'] & karsi_yogunluk['Normal'], yesil_isik['Orta']),
    ctrl.Rule(kuyruk['Orta'] & bekleme['Uzun'] & karsi_yogunluk['Normal'], yesil_isik['Uzun']),
    ctrl.Rule(kuyruk['Orta'] & bekleme['Uzun'] & karsi_yogunluk['Yuksek'], yesil_isik['Orta']),
    ctrl.Rule(kuyruk['Cok'] & bekleme['Kisa'] & karsi_yogunluk['Dusuk'], yesil_isik['Uzun']),
    ctrl.Rule(kuyruk['Cok'] & bekleme['Kisa'] & karsi_yogunluk['Yuksek'], yesil_isik['Orta']),
    ctrl.Rule(kuyruk['Cok'] & bekleme['Orta'] & karsi_yogunluk['Dusuk'], yesil_isik['Uzun']),
    ctrl.Rule(kuyruk['Cok'] & bekleme['Uzun'] & karsi_yogunluk['Normal'], yesil_isik['Uzun']),
    ctrl.Rule(kuyruk['Cok'] & bekleme['Uzun'] & karsi_yogunluk['Yuksek'], yesil_isik['Uzun'])
]

isik_ctrl = ctrl.ControlSystem(rules)
isik_simulasyonu = ctrl.ControlSystemSimulation(isik_ctrl)

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Bulanık Mantık - Akıllı Trafik Işıkları Sistemi")
        self.geometry("1200x750")

        self.left_frame = ctk.CTkFrame(self, width=380)
        self.left_frame.pack(side="left", fill="y", padx=20, pady=20)

        ctk.CTkLabel(self.left_frame, text="Giriş Parametreleri", font=("Arial", 20, "bold")).pack(pady=20)

        self.lbl_kuyruk = ctk.CTkLabel(self.left_frame, text="Kuyruk Uzunluğu (Araç): 15", font=("Arial", 14))
        self.lbl_kuyruk.pack(pady=(10, 0))
        self.slider_kuyruk = ctk.CTkSlider(self.left_frame, from_=0, to=50, command=self.update_labels)
        self.slider_kuyruk.set(15)
        self.slider_kuyruk.pack(pady=10)

        self.lbl_bekleme = ctk.CTkLabel(self.left_frame, text="Bekleme Süresi (sn): 45", font=("Arial", 14))
        self.lbl_bekleme.pack(pady=(10, 0))
        self.slider_bekleme = ctk.CTkSlider(self.left_frame, from_=0, to=120, command=self.update_labels)
        self.slider_bekleme.set(45)
        self.slider_bekleme.pack(pady=10)

        self.lbl_karsi = ctk.CTkLabel(self.left_frame, text="Karşı Şerit Yoğunluğu (%): 60", font=("Arial", 14))
        self.lbl_karsi.pack(pady=(10, 0))
        self.slider_karsi = ctk.CTkSlider(self.left_frame, from_=0, to=100, command=self.update_labels)
        self.slider_karsi.set(60)
        self.slider_karsi.pack(pady=10)

        self.btn_hesapla = ctk.CTkButton(self.left_frame, text="Hesapla", font=("Arial", 16, "bold"), height=40, fg_color="#2FA572", hover_color="#217A54", command=self.hesapla)
        self.btn_hesapla.pack(pady=30)

        self.btn_grafikler = ctk.CTkButton(self.left_frame, text="Üyelik Fonksiyonlarını Gör", fg_color="#3B8ED0", hover_color="#256BA1", command=self.uyelik_fonksiyonlarini_goster)
        self.btn_grafikler.pack(pady=10)

        self.right_frame = ctk.CTkFrame(self)
        self.right_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.lbl_sonuc = ctk.CTkLabel(self.right_frame, text="Sonuç Hesaplanıyor...", font=("Arial", 22, "bold"), text_color="#2FA572")
        self.lbl_sonuc.pack(pady=15)

        ctk.CTkLabel(self.right_frame, text="📋 Aktif Kurallar:", font=("Arial", 15, "bold")).pack(anchor="w", padx=25)
        self.txt_kurallar = ctk.CTkTextbox(self.right_frame, height=130, font=("Arial", 13), fg_color="#1E1E1E")
        self.txt_kurallar.pack(fill="x", padx=25, pady=5)

        self.fig = Figure(figsize=(6, 3.5), facecolor='#2B2B2B')
        self.ax = self.fig.add_subplot(111)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.right_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=25, pady=15)
        
        self.hesapla()

    def update_labels(self, value=None):
        self.lbl_kuyruk.configure(text=f"Kuyruk Uzunluğu (Araç): {int(self.slider_kuyruk.get())}")
        self.lbl_bekleme.configure(text=f"Bekleme Süresi (sn): {int(self.slider_bekleme.get())}")
        self.lbl_karsi.configure(text=f"Karşı Şerit Yoğunluğu (%): {int(self.slider_karsi.get())}")

    def style_axis(self, axis, title):
        axis.set_facecolor('#2B2B2B')
        axis.tick_params(colors='white', labelsize=10)
        axis.xaxis.label.set_color('white')
        axis.yaxis.label.set_color('white')
        axis.set_title(title, color='white', fontsize=12, fontweight='bold')
        axis.grid(True, linestyle='--', alpha=0.3)
        for spine in axis.spines.values():
            spine.set_color('white')

    def hesapla(self):
        v_kuyruk = int(self.slider_kuyruk.get())
        v_bekleme = int(self.slider_bekleme.get())
        v_karsi = int(self.slider_karsi.get())

        isik_simulasyonu.input['Kuyruk Uzunlugu (Araç)'] = v_kuyruk
        isik_simulasyonu.input['Bekleme Suresi (sn)'] = v_bekleme
        isik_simulasyonu.input['Karsi Yol Yogunlugu (%)'] = v_karsi
        
        isik_simulasyonu.compute()
        cikis_degeri = isik_simulasyonu.output['Yesil Isik Suresi (sn)']
        
        self.lbl_sonuc.configure(text=f"Durulaştırma Sonucu (Yeşil Işık): {cikis_degeri:.2f} saniye")

        k_az = fuzz.interp_membership(kuyruk.universe, kuyruk['Az'].mf, v_kuyruk)
        k_orta = fuzz.interp_membership(kuyruk.universe, kuyruk['Orta'].mf, v_kuyruk)
        k_cok = fuzz.interp_membership(kuyruk.universe, kuyruk['Cok'].mf, v_kuyruk)
        b_kisa = fuzz.interp_membership(bekleme.universe, bekleme['Kisa'].mf, v_bekleme)
        b_orta = fuzz.interp_membership(bekleme.universe, bekleme['Orta'].mf, v_bekleme)
        b_uzun = fuzz.interp_membership(bekleme.universe, bekleme['Uzun'].mf, v_bekleme)
        y_dusuk = fuzz.interp_membership(karsi_yogunluk.universe, karsi_yogunluk['Dusuk'].mf, v_karsi)
        y_normal = fuzz.interp_membership(karsi_yogunluk.universe, karsi_yogunluk['Normal'].mf, v_karsi)
        y_yuksek = fuzz.interp_membership(karsi_yogunluk.universe, karsi_yogunluk['Yuksek'].mf, v_karsi)

        r1 = min(k_az, b_kisa, y_dusuk)     
        r2 = min(k_az, b_kisa, y_normal)   
        r3 = min(k_az, b_kisa, y_yuksek)    
        r4 = min(k_az, b_orta, y_dusuk)     
        r5 = min(k_az, b_orta, y_yuksek)   
        r6 = min(k_orta, b_kisa, y_dusuk)  
        r7 = min(k_orta, b_kisa, y_yuksek) 
        r8 = min(k_orta, b_orta, y_normal)  
        r9 = min(k_orta, b_uzun, y_normal)  
        r10 = min(k_orta, b_uzun, y_yuksek) 
        r11 = min(k_cok, b_kisa, y_dusuk)   
        r12 = min(k_cok, b_kisa, y_yuksek) 
        r13 = min(k_cok, b_orta, y_dusuk)   
        r14 = min(k_cok, b_uzun, y_normal) 
        r15 = min(k_cok, b_uzun, y_yuksek)  

        kurallar_metni = ""
        if r1 > 0: kurallar_metni += f"Kural 1 (Şiddet: {r1:.2f}): EĞER Kuyruk Az VE Bekleme Kısa VE Karşı Düşük İSE Yeşil Kısa\n"
        if r2 > 0: kurallar_metni += f"Kural 2 (Şiddet: {r2:.2f}): EĞER Kuyruk Az VE Bekleme Kısa VE Karşı Normal İSE Yeşil Kısa\n"
        if r3 > 0: kurallar_metni += f"Kural 3 (Şiddet: {r3:.2f}): EĞER Kuyruk Az VE Bekleme Kısa VE Karşı Yüksek İSE Yeşil Kısa\n"
        if r4 > 0: kurallar_metni += f"Kural 4 (Şiddet: {r4:.2f}): EĞER Kuyruk Az VE Bekleme Orta VE Karşı Düşük İSE Yeşil Orta\n"
        if r5 > 0: kurallar_metni += f"Kural 5 (Şiddet: {r5:.2f}): EĞER Kuyruk Az VE Bekleme Orta VE Karşı Yüksek İSE Yeşil Kısa\n"
        if r6 > 0: kurallar_metni += f"Kural 6 (Şiddet: {r6:.2f}): EĞER Kuyruk Orta VE Bekleme Kısa VE Karşı Düşük İSE Yeşil Orta\n"
        if r7 > 0: kurallar_metni += f"Kural 7 (Şiddet: {r7:.2f}): EĞER Kuyruk Orta VE Bekleme Kısa VE Karşı Yüksek İSE Yeşil Kısa\n"
        if r8 > 0: kurallar_metni += f"Kural 8 (Şiddet: {r8:.2f}): EĞER Kuyruk Orta VE Bekleme Orta VE Karşı Normal İSE Yeşil Orta\n"
        if r9 > 0: kurallar_metni += f"Kural 9 (Şiddet: {r9:.2f}): EĞER Kuyruk Orta VE Bekleme Uzun VE Karşı Normal İSE Yeşil Uzun\n"
        if r10 > 0: kurallar_metni += f"Kural 10 (Şiddet: {r10:.2f}): EĞER Kuyruk Orta VE Bekleme Uzun VE Karşı Yüksek İSE Yeşil Orta\n"
        if r11 > 0: kurallar_metni += f"Kural 11 (Şiddet: {r11:.2f}): EĞER Kuyruk Çok VE Bekleme Kısa VE Karşı Düşük İSE Yeşil Uzun\n"
        if r12 > 0: kurallar_metni += f"Kural 12 (Şiddet: {r12:.2f}): EĞER Kuyruk Çok VE Bekleme Kısa VE Karşı Yüksek İSE Yeşil Orta\n"
        if r13 > 0: kurallar_metni += f"Kural 13 (Şiddet: {r13:.2f}): EĞER Kuyruk Çok VE Bekleme Orta VE Karşı Düşük İSE Yeşil Uzun\n"
        if r14 > 0: kurallar_metni += f"Kural 14 (Şiddet: {r14:.2f}): EĞER Kuyruk Çok VE Bekleme Uzun VE Karşı Normal İSE Yeşil Uzun\n"
        if r15 > 0: kurallar_metni += f"Kural 15 (Şiddet: {r15:.2f}): EĞER Kuyruk Çok VE Bekleme Uzun VE Karşı Yüksek İSE Yeşil Uzun\n"

        self.txt_kurallar.delete("1.0", tk.END)
        self.txt_kurallar.insert(tk.END, kurallar_metni if kurallar_metni else "Mevcut değerler için aktif bir kural tetiklenmedi.")

        akt_kisa = max(r1, r2, r3, r5, r7, 0)
        akt_orta = max(r4, r6, r8, r10, r12, 0)
        akt_uzun = max(r9, r11, r13, r14, r15, 0)

       
        yesil_kisa_kirpilmis = np.fmin(akt_kisa, yesil_isik['Kisa'].mf)
        yesil_orta_kirpilmis = np.fmin(akt_orta, yesil_isik['Orta'].mf)
        yesil_uzun_kirpilmis = np.fmin(akt_uzun, yesil_isik['Uzun'].mf)

       
        birlesik_alan = np.fmax(yesil_kisa_kirpilmis, np.fmax(yesil_orta_kirpilmis, yesil_uzun_kirpilmis))


        self.ax.clear()
        
        self.ax.plot(yesil_isik.universe, yesil_isik['Kisa'].mf, '#3B8ED0', linewidth=1.5, linestyle='--', alpha=0.5)
        self.ax.plot(yesil_isik.universe, yesil_isik['Orta'].mf, '#2FA572', linewidth=1.5, linestyle='--', alpha=0.5)
        self.ax.plot(yesil_isik.universe, yesil_isik['Uzun'].mf, '#E74C3C', linewidth=1.5, linestyle='--', alpha=0.5)
        
        self.ax.fill_between(yesil_isik.universe, np.zeros_like(yesil_isik.universe), birlesik_alan, facecolor='#F39C12', alpha=0.6, label='Bulanık Çıktı Alanı')
    
        self.ax.plot(yesil_isik.universe, yesil_kisa_kirpilmis, '#3B8ED0', linewidth=2)
        self.ax.plot(yesil_isik.universe, yesil_orta_kirpilmis, '#2FA572', linewidth=2)
        self.ax.plot(yesil_isik.universe, yesil_uzun_kirpilmis, '#E74C3C', linewidth=2)

        self.ax.axvline(x=cikis_degeri, color='#F1C40F', linestyle='-', linewidth=3, label=f'Centroid Sonuç: {cikis_degeri:.1f} sn')
        
        self.style_axis(self.ax, "Durulaştırma (Centroid) Çıktı Grafiği")
        self.ax.set_xlabel("Yeşil Işık Süresi (Saniye)")
        self.ax.set_ylabel("Üyelik Derecesi")
        self.ax.legend(loc='upper right', facecolor='#1E1E1E', labelcolor='white')
        
        self.fig.tight_layout()
        self.canvas.draw()

    def uyelik_fonksiyonlarini_goster(self):
        plt.ion() 
        fig_mf, axs = plt.subplots(2, 2, figsize=(10, 7))
        fig_mf.canvas.manager.set_window_title('Sistem Üyelik Fonksiyonları Paneli')
        
        axs[0, 0].plot(kuyruk.universe, kuyruk['Az'].mf, 'b', linewidth=2, label='Az')
        axs[0, 0].plot(kuyruk.universe, kuyruk['Orta'].mf, 'g', linewidth=2, label='Orta')
        axs[0, 0].plot(kuyruk.universe, kuyruk['Cok'].mf, 'r', linewidth=2, label='Çok')
        axs[0, 0].set_title('Giriş 1: Kuyruk Uzunluğu (Araç)')
        axs[0, 0].legend()
        
        axs[0, 1].plot(bekleme.universe, bekleme['Kisa'].mf, 'b', linewidth=2, label='Kısa')
        axs[0, 1].plot(bekleme.universe, bekleme['Orta'].mf, 'g', linewidth=2, label='Orta')
        axs[0, 1].plot(bekleme.universe, bekleme['Uzun'].mf, 'r', linewidth=2, label='Uzun')
        axs[0, 1].set_title('Giriş 2: Bekleme Süresi (sn)')
        axs[0, 1].legend()
        
        axs[1, 0].plot(karsi_yogunluk.universe, karsi_yogunluk['Dusuk'].mf, 'b', linewidth=2, label='Düşük')
        axs[1, 0].plot(karsi_yogunluk.universe, karsi_yogunluk['Normal'].mf, 'g', linewidth=2, label='Normal')
        axs[1, 0].plot(karsi_yogunluk.universe, karsi_yogunluk['Yuksek'].mf, 'r', linewidth=2, label='Yüksek')
        axs[1, 0].set_title('Giriş 3: Karşı Yol Yoğunluğu (%)')
        axs[1, 0].legend()
        
        axs[1, 1].plot(yesil_isik.universe, yesil_isik['Kisa'].mf, 'b', linewidth=2, label='Kısa')
        axs[1, 1].plot(yesil_isik.universe, yesil_isik['Orta'].mf, 'g', linewidth=2, label='Orta')
        axs[1, 1].plot(yesil_isik.universe, yesil_isik['Uzun'].mf, 'r', linewidth=2, label='Uzun')
        axs[1, 1].set_title('Çıkış: Yeşil Işık Süresi (sn)')
        axs[1, 1].legend()
        
        for ax in axs.flat:
            ax.set_ylim(-0.05, 1.05)
            ax.grid(True, linestyle='--', alpha=0.5)
        
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    app = App()
    app.mainloop()
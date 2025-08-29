import os
import time
import shutil
import tkinter as tk
from tkinter import filedialog

def case_insensitive_search(term, line):
    return term.lower() in line.lower()

def search_and_save(folder_path, search_term):
    search_term = search_term.replace('/', '_')

    current_dir = os.path.dirname(os.path.abspath(__file__)) 
    result_file_path = os.path.join(current_dir, f"{search_term.replace(' ', '_')}.txt")

    total_files = sum([len(files) for r, d, files in os.walk(folder_path) if any(f.endswith('.txt') for f in files)])
    processed_files = 0
    found_lines = 0
    start_time = time.time()
    
    try:
        with open(result_file_path, 'w', encoding='utf-8') as result_file:
            while processed_files < total_files:
                for root_dir, dirs, files in os.walk(folder_path):
                    for file_name in files:
                        if file_name.endswith('.txt'):
                            processed_files += 1
                            file_path = os.path.join(root_dir, file_name)
                            try:
                                with open(file_path, 'r', encoding='utf-8') as file:
                                    for line in file:
                                        if case_insensitive_search(search_term, line):
                                            result_file.write(line)
                                            found_lines += 1
                            except UnicodeDecodeError:
                                with open(file_path, 'r', encoding='ISO-8859-1') as file:
                                    for line in file:
                                        if case_insensitive_search(search_term, line):
                                            result_file.write(line)
                                            found_lines += 1

                            elapsed_time = time.time() - start_time
                            files_left = total_files - processed_files
                            progress_percent = (processed_files / total_files) * 100

                            if processed_files > 0:
                                avg_time_per_file = elapsed_time / processed_files
                                estimated_time_left = avg_time_per_file * files_left
                            else:
                                estimated_time_left = 0

                            # Temiz ekran
                            os.system('cls' if os.name == 'nt' else 'clear')

                            # Sürekli güncelleme
                            print(f"Tahmini Bitiş Süresi: {estimated_time_left / 60:.2f} dakika")
                            print(f"Bulunan Satır Sayısı: {found_lines}")
                            print(f"Geçen Süre: {elapsed_time / 60:.2f} dakika")
                            print(f"İşlenen Dosya: {processed_files}/{total_files} ({progress_percent:.2f}% tamamlandı)")
                            print(f"Kalan Dosya: {files_left}")

        print(f"Arama sonuçları '{result_file_path}' dosyasına kaydedildi.")
        print(f"Toplam {found_lines} satır bulundu.")
    except Exception as e:
        print(f"Hata oluştu: {e}")

def select_folder():
    # tkinter kullanarak klasör seçme penceresi açma
    root = tk.Tk()
    root.withdraw()  # Ana pencereyi gizle
    folder_path = filedialog.askdirectory(title="Arama yapılacak klasörü seçin")
    return folder_path

def main():
    while True:
        print("\033[94m")  # Mavi renk
        print("---- Arama Menüsü ----")
        print("1. Search")
        print("0. Çıkış")
        
        choice = input("Bir seçenek girin: ")

        if choice == '1':
            # Klasör seçimi
            folder_path = select_folder()
            if not folder_path:
                print("Geçersiz klasör yolu veya seçim iptal edildi!")
                continue

            search_term = input("Aranacak terimi girin: ")

            # Arama fonksiyonunu çağır
            search_and_save(folder_path, search_term)
        elif choice == '0':
            print("Çıkılıyor...")
            break
        else:
            print("Geçersiz seçim! Lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()

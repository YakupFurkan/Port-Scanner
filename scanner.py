import socket
import threading
import argparse
import time
import json
from datetime import datetime
from tqdm import tqdm
from utils import *

class PortScanner:
    def __init__(self, target, start_port, end_port, threads=100, timeout=1):
        self.target = target
        self.start_port = start_port
        self.end_port = end_port
        self.threads = threads
        self.timeout = timeout
        self.open_ports = []
        self.lock = threading.Lock()
        
    def scan_port(self, port):
        """Tek bir portu tarar"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target, port))
            
            if result == 0:
                service = get_service_name(port)
                with self.lock:
                    self.open_ports.append({
                        'port': port,
                        'service': service,
                        'state': 'open'
                    })
                    print_success(f"Port {port} OPEN - Service: {service}")
            
            sock.close()
        except socket.gaierror:
            print_error("Hostname çözümlenemedi")
        except socket.error:
            pass
    
    def scan(self):
        """Tüm port aralığını tarar"""
        print_info(f"Hedef: {self.target}")
        print_info(f"Port Aralığı: {self.start_port}-{self.end_port}")
        print_info(f"Thread Sayısı: {self.threads}")
        print_info(f"Tarama başlatılıyor...\n")
        
        start_time = time.time()
        
        # Port listesi
        ports = range(self.start_port, self.end_port + 1)
        
        # Progress bar ile tarama
        with tqdm(total=len(ports), desc="Taranıyor", unit="port") as pbar:
            threads_list = []
            
            for port in ports:
                # Thread oluştur
                thread = threading.Thread(target=self._scan_with_progress, args=(port, pbar))
                threads_list.append(thread)
                thread.start()
                
                # Thread sayısını sınırla
                if len(threads_list) >= self.threads:
                    for t in threads_list:
                        t.join()
                    threads_list = []
            
            # Kalan thread'leri bekle
            for t in threads_list:
                t.join()
        
        end_time = time.time()
        elapsed_time = end_time - start_time
        
        # Sonuçları göster
        self.display_results(elapsed_time)
    
    def _scan_with_progress(self, port, pbar):
        """Progress bar ile port tarama"""
        self.scan_port(port)
        pbar.update(1)
    
    def display_results(self, elapsed_time):
        """Tarama sonuçlarını gösterir"""
        print("\n" + "="*50)
        print_info(f"Tarama tamamlandı!")
        print_info(f"Süre: {elapsed_time:.2f} saniye")
        print_info(f"Toplam açık port: {len(self.open_ports)}")
        print("="*50 + "\n")
        
        if self.open_ports:
            print(f"{Fore.CYAN}Açık Portlar:{Style.RESET_ALL}\n")
            print(f"{'PORT':<10} {'DURUM':<10} {'SERVİS':<20}")
            print("-" * 40)
            
            for port_info in sorted(self.open_ports, key=lambda x: x['port']):
                print(f"{port_info['port']:<10} {Fore.GREEN}{port_info['state']:<10}{Style.RESET_ALL} {port_info['service']:<20}")
        else:
            print_error("Açık port bulunamadı!")
    
    def save_results(self, filename=None):
        """Sonuçları dosyaya kaydeder"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"scan_results_{self.target}_{timestamp}.json"
        
        results = {
            'target': self.target,
            'scan_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'port_range': f"{self.start_port}-{self.end_port}",
            'open_ports': self.open_ports,
            'total_open_ports': len(self.open_ports)
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=4, ensure_ascii=False)
        
        print_success(f"Sonuçlar kaydedildi: {filename}")

def main():
    print_banner()
    
    parser = argparse.ArgumentParser(description='Advanced Port Scanner')
    parser.add_argument('-t', '--target', required=True, help='Hedef IP adresi')
    parser.add_argument('-s', '--start', type=int, default=1, help='Başlangıç portu (varsayılan: 1)')
    parser.add_argument('-e', '--end', type=int, default=1000, help='Bitiş portu (varsayılan: 1000)')
    parser.add_argument('-th', '--threads', type=int, default=100, help='Thread sayısı (varsayılan: 100)')
    parser.add_argument('-o', '--output', help='Sonuçları kaydetmek için dosya adı')
    
    args = parser.parse_args()
    
    # IP validasyonu
    if not validate_ip(args.target):
        print_error("Geçersiz IP adresi!")
        return
    
    # Scanner oluştur ve tara
    scanner = PortScanner(args.target, args.start, args.end, args.threads)
    scanner.scan()
    
    # Sonuçları kaydet
    if args.output or len(scanner.open_ports) > 0:
        scanner.save_results(args.output)

if __name__ == "__main__":
    main()
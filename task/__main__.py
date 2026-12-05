import argparse
import ipaddress

from task.traceroute import Traceroute

parser = argparse.ArgumentParser(prog="traceroute",
                                 usage='%(prog)s [OPTIONS] IP_ADDRESS {tcp|udp|icmp}',
                                 description="Выводит маршрут до указанного IP-адреса с использованием протоколов TCP, UDP или ICMP.", )
parser.add_argument("-t", "--timeout", type=int, default=2, help="Время ожидания ответа в секундах, больше 0 (по умолчанию: 2).")
parser.add_argument("-p", "--port", type=int, default=33434, help="Порт для TCP/UDP от 1 до 65535 (по умолчанию: 33434).")
parser.add_argument("-n", "--max_hops", type=int, default=30,
                    help="Максимальное количество запросов от 1 до 255 (по умолчанию: 30).")
parser.add_argument("-v", "--verbose", action="store_true", help="Вывод номера автономной системы.")
parser.add_argument("ip_address", help="IP-адрес назначения для трассировки маршрута.")
parser.add_argument("protocol", choices=["tcp", "udp", "icmp"], help="Протокол для использования (tcp, udp или icmp).")
args = parser.parse_args()
try:
    ipaddress.ip_address(args.ip_address)
except ValueError:
    parser.error("укажите корректный IPv4 или IPv6 адрес")

if args.timeout <= 0:
    parser.error("время ожидания должно быть больше 0")
if not 1 <= args.max_hops <= 255:
    parser.error("максимальное количество запросов должно быть от 1 до 255")
if not 1 <= args.port <= 65535:
    parser.error("порт должен быть от 1 до 65535")

print(Traceroute.trace(args.ip_address, args.protocol, args.timeout, args.max_hops, args.port, args.verbose))

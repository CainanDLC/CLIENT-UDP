import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:
    while True:
        msg = input("Mensagem: ") + "\n"
        if msg == "sair\n":
            print("Saindo...")
            client.close()
            break
        client.sendto(msg.encode(), ("127.0.0.1", 4433))
        data, sender = client.recvfrom(1024)
        print(sender[0] + ": " + data.decode())
        if data.decode()  == "sair\n":
            print("Saindo...")
            client.close()
            break

except Exception as error:
    print("Algum erro ocorreu")
    print(error)


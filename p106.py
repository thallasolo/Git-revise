class EmailSender:
    def send(self, to, msg):
        self.__connect()
        self.__format(msg)
        self.__transmit(to)
        print("Email sent!")

    def __connect(self):
        print("Connecting to the server!!..")

    def __format(self, message):
        print("Forwarding message..")

    def __transmit(self, to):
        print(f"sending to {to}")


email = EmailSender()
email.send("fukerzaham@gamilcom", "how are u saleyyyy")
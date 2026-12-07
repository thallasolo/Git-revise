class emailsender:
    def send(self,to,msg):
        self.__connect()
        self.__transmit(to)
        self.__format(msg)
        print("Email sent..")
    def __connect(self):
        print("Connecting to the server..")
    def __format(self,msg):
        print("Formatting message..")
    def __transmit(self,to):
        print(f"Sending to {to}")

email = emailsender()
email.send("solomon242@gamil.com","Hi i am under water please save me")
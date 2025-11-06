"""
title: server/client project
author: Yves Alon Numa
date: 4.11.2025
description: this is the server code
to the server the client connecting and sends him the commands:
rand, time and name until the command exit that disconnect this user from the server and the server can handle other client
"""
import asyncio
import logging
import socket
import random
import datetime

MAX_PACKET = 1024
QUEUE_LENGTH = 1

def main():
    """
    Main function for the server that the client will use and sent exit/rand/time/name commands to
    """
    while True:
        try:
            my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            my_socket.bind(('0.0.0.0', 8820))
            my_socket.listen(QUEUE_LENGTH)
            client_socket, client_address = my_socket.accept()
            while True:
                try:
                    user_request = client_socket.recv(MAX_PACKET).decode()
                    if user_request != '':
                        logging.info("Server Received: " + user_request)
                    if (user_request == "RAND"):
                        client_socket.send(str(rand()).encode())
                    elif (user_request == "TIME"):
                        client_socket.send(time().encode())
                    elif (user_request == "NAME"):
                        client_socket.send(name().encode())
                except socket.error as err:
                    print("received error: " + str(err))
                    logging.info("Server Received Error")

        except socket.error as err:
            print("received error: " + str(err))
            logging.info("Server Received Error")


def rand():
    """
    function for 'rand' command by the client
    :return: random num from 1 to 10, inclode 10
    """
    return random.randrange(1,11)


def name():
    """
    function for 'name' command by the client
    :return: the name of the server
    """
    return "yves alon numa server"


def time():
    """
    function for 'time' command by the client
    :return: the current time
    """
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


if __name__ == "__main__":
    logging.basicConfig(filename="server.log",
                        format='%(asctime)s %(message)s',
                        filemode='w')

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    assert name() == "yves alon numa server", "assert test failed"
    assert 1 <= int(rand()) <= 10, "Assert Test Failed"
    logging.info("all asserts passed")
    main()
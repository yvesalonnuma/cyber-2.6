"""
title: server/client project
author: Yves Alon Numa
date: 4.11.2025
description: this is the client code
the client connect to the server and sents him commands (rand name and time)
until the command exit that disconect him from the server
"""
import logging
import socket

MAX_PACKET = 1024

def main():
    """
    Main function for the client that sends commands to the server (rand,time,name, exit commands)
    :return:
    """
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    my_socket.connect(('127.0.0.1', 8820))
    while True:
        while True:
            user_request = input("Enter your request: ").upper()
            if check_user_request(user_request) == True:
                logging.info("valid request")
                break
            logging.info("invalid request")
        if user_request == "EXIT":
            print("The client disconnected from the server")
            logging.info("The client disconnected from the server")
            break
        try:
            my_socket.send(user_request.encode())
            print("Server response: ", my_socket.recv(MAX_PACKET).decode())
        except Exception as e:
            print("Something Went Wrong")
            logging.error("Something Went Wrong")
    my_socket.close()


def check_user_request(user_request):
    """
    Check if the user request is valid
    :param user_request:  the user request to be checked to see if it is valid to send to the server
    :return: true if the user request is valid, false otherwise
    """
    if (user_request == "EXIT" or user_request == "NAME" or user_request == "TIME" or user_request == "RAND"):
        return True
    return False


if __name__ == "__main__":
    logging.basicConfig(filename="client.log",
                        format='%(asctime)s %(message)s',
                        filemode='w')

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    MAX_PACKET = 1024
    assert check_user_request("EXIT") == True, "assert test failed"
    assert check_user_request("NAME") == True, "assert test failed"
    assert check_user_request("") == False, "assert test failed"
    logging.info("all the asserts passed")
    main()
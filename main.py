import uvicorn

if __name__ == "__main__" :
    uvicorn.run("app.app:app", host="127.0.0.1", port=8002, reload=True)
                #folder.file:object
                #run on any available domain, localhost here, on private IP address,
                #anyone else would be able to run if they know the private IP address of device

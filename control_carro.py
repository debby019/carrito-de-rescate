from flask import Flask, request, jsonify
from flask_cors import CORS
import serial
import time


app = Flask(__name__)
CORS(app)

arduino = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
time.sleep(2)

@app.post("/cmd")
def cmd():
	data = request.json.get("cmd", "")
	if data:
		arduino.write(data.encode())
		arduino.flush()
		return jsonify({"ok": True})
	return jsonify({"ok": False})

@app.get("/sensores")
def sensores():

	mq2 = mq135 = temp = hum = 0

	try:
		line = arduino.readline().decode().strip()
		parts = line.split(",")
		
		for p in parts:
			if "MQ2:" in p:
				mq2 = int(p.split(":")[1])
			elif "MQ135:" in p:
				mq135 = int(p.split(":")[1])
			elif "T:" in p:
				temp = float(p.split(":")[1])
			elif "H:" in p:
				hum = float(p.split(":")[1])
	except:
		pass
	return jsonify({
		"mq2": mq2,
		"mq135": mq135,
		"temp": temp,
		"hum": hum
		})

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)


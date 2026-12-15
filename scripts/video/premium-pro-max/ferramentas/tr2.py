import json,sys
from faster_whisper import WhisperModel
m=WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo",device="cpu",compute_type="int8")
import subprocess,numpy as np
au=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
seg,_=m.transcribe(au,language=(sys.argv[3] if len(sys.argv)>3 else "pt"),word_timestamps=True,vad_filter=False)
W=[[w.word.strip(),round(w.start,2),round(w.end,2)] for s in seg for w in s.words]
json.dump(W,open(sys.argv[2],'w'),ensure_ascii=False)
print(len(W))

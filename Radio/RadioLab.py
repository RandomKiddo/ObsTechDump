from run_sdrplay_integration import run_sdrplay_integration, bias_tee_on
import SoapySDR
import subprocess

bias_tee_on()

response = subprocess.call([r'C:\Users\lab\Anaconda3\Library\bin\bias_tee_on.bat'])
print(response)

from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m_%d_%H_%M_%S")
filename = f"drift_scan_{timestamp}.fits"

run_sdrplay_integration(altitude=26.7, azimuth=175, sample_time_s=60,
                        observatory_latitude=29.65, observatory_longitude=-82.32,
                        obs_type='driftscan', freqcorr=1, output_filename=".\\Data\\DriftScan\\" + filename)

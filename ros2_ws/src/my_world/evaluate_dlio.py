import subprocess
import os


script_dir = os.path.dirname(os.path.abspath(__file__))

venv_bin = os.path.join(script_dir, "..", "ros2_env", "bin")

bag_dir = os.path.join(script_dir, "bagfiles", "dlio_eval")


bag_file = "dlio_eval_0.mcap"
os.chdir(bag_dir)

evo_traj = os.path.join(venv_bin, "evo_traj")
evo_ape  = os.path.join(venv_bin, "evo_ape")

subprocess.run([evo_traj, "bag2", bag_file, "/ground_truth/pose",
                "--save_as_tum", "-f"])

subprocess.run([evo_traj, "bag2", bag_file, "/dlio/odom_node/pose",
                "--save_as_tum", "-f"])

subprocess.run([evo_ape, "tum",
                "ground_truth_pose.tum",
                "dlio_odom_node_pose.tum",
                "-a", "-r", "full"])

subprocess.run([evo_traj, "tum",
                "ground_truth_pose.tum",
                "dlio_odom_node_pose.tum",
                "-a", "--ref", "ground_truth_pose.tum",
                "-p", "--plot_mode", "xy"])

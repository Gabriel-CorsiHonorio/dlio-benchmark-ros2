# LiDAR–Inertial Odometry Benchmark (ROS 2 Jazzy)

This project aims to implement and evaluate modern **LiDAR–Inertial Odometry (LIO)** algorithms for autonomous navigation systems.  
Starting with **DLIO (Direct LiDAR–Inertial Odometry)**, the study involves running simulated datasets generated in **Gazebo Harmonic** to estimate the trajectory of a moving vehicle and compare performance metrics such as trajectory accuracy and computation time.

The results will provide insights into the localization capabilities of different LIO methods, a core component of **ADAS** and **autonomous driving systems**.

---

## Objectives

- Run **DLIO** on simulated LiDAR + IMU data in Gazebo  
- Evaluate **trajectory accuracy** and **runtime performance**  
- Perform **benchmark comparisons** with other odometry methods  
- Conduct **quantitative analysis** using **EVO** (trajectory error, runtime)  
- Visualize **estimated vs. ground-truth** trajectories  

---

## Implementation Steps

1. Use the existing sonoma raceway world.  
2. Modify the car by adding an **IMU sensor** and a **Velodyne 3D LiDAR**.  
3. Collect and process data using **DLIO**.  
4. Evaluate results using **EVO**.  

---

## Technologies Used

- **ROS 2 Jazzy**
- **Gazebo Harmonic**
- **DLIO (Direct LiDAR–Inertial Odometry)**
- **EVO (Evaluation of Odometry and SLAM)**  
- **Python / C++**

---


## **Process Overview**

To evaluate DLIO in a controlled and repeatable environment, I set up a complete pipeline integrating **Gazebo**, **ROS 2**, **DLIO**, and **EVO**.
The workflow proceeds as follows:


1. **ROS–Gazebo Bridges**
   I use **three ros_gz bridges** to bring the simulated data into ROS 2:

   * Car position
   * Sensor pointcloud
   * IMU readings

   **Actual topics used in the experiment:**

   | Purpose           | Gazebo Topic        | ROS2 Topic               |
   | ----------------- | ------------------- | ------------------------ |
   | Ground-truth pose | `/world/sonoma/pose/info` | `/position/info` |
   | IMU      | `/world/sonoma/model/prius_hybrid/link/imu_link/sensor/imu_sensor/imu`     | `/imu_raw`             |
   | LiDAR points               | `/world/sonoma/model/prius_hybrid/link/scan_omni/sensor/scan_omni/scan/points`              | `/points_raw`               |

2. **Ground Truth Conversion Node**
   A dedicated ROS 2 node reads the car’s position and converts it into a format compatible with **EVO**:

   ```
   /ground_truth/pose'
   ```
   This becomes the reference trajectory for evaluation.

3. **Running DLIO**
   DLIO consumes the LiDAR and IMU data. It estimates the trajectory in real time and publishes:

   ```
   /dlio/odom_node/pose
   ```

4. **Recording the Evaluation Bag**
   During the whole simulation, a rosbag is recorded with:

   * DLIO odometry
   * Ground-truth trajectory

5. **Offline Evaluation**
   After the simulation ends:

   * The rosbag is processed with **EVO**
   * Estimated trajectory is compared against the ground truth
   * Metrics and plots are generated

---

## **Results & Visualization**

---

### **Modified Toyota Prius Model (with custom LiDAR & IMU)**


<img src="images/Modified_car.png" alt="Modified Car" width="400">

---

### **Example DLIO Estimated Trajectory (RViz)**

*Trajectory produced in real time by DLIO.*

<img src="images/Rviz_path.png" alt="Rviz trajectory" width="50%">

---

### **EVO Evaluation Metrics**

| Metric     | Value            |
| ---------- | ---------------- |
| **max**    | 98.159371        |
| **mean**   | 37.539319        |
| **median** | 29.568898        |
| **min**    | 2.173434         |
| **rmse**   | 42.722240        |
| **sse**    | 7,439,473.418657 |
| **std**    | 20.395815        |

---

### **Ground Truth vs DLIO Estimated Trajectory**

<img src="images/Compared_trajectory_final.png" alt="Compared trajectories" width="500">


---


## **How to Use This Project**

Follow the steps below to run the full simulation, record data, and evaluate DLIO results.

---

## **1 Clone the repository**

```bash
git clone https://github.com/Gabriel-CorsiHonorio/dlio-benchmark-ros2.git
cd dlio-benchmark-ros2
```

---

## **2 Build the ROS 2 workspace**

⚠️ **Important:**
To visualize RViz correctly, open
`data_topics/launch/run_full_simulation.launch.py`
and update the variable:

```
rviz_dir = "<your_local_path_to_rviz_config>"
```

Then build the workspace from:

```bash
cd ros2_ws/src
colcon build --packages-select data_topics
source ../install/setup.bash
```

---

## **3 Launch the full simulation (Gazebo + Bridges + DLIO + RViz)**

From the workspace root:

```bash
ros2 launch data_topics run_full_simulation.launch.py
```

This will automatically start:

* Gazebo Sonoma world
* Gazebo–ROS 2 bridges
* DLIO node
* RViz visualization

---

## **4 Start recording evaluation data**

Open a **new terminal**, go to the bagfiles directory:

```bash
cd ros2_ws/src/my_world/bagfiles
```

Remove previous results:

```bash
rm -rf dlio_eval
```

Start recording:

```bash
ros2 bag record -o dlio_eval \
  /ground_truth/pose \
  /dlio/odom_node/pose \
  /clock
```

---

## **5 Drive the simulated car**

Use keyboard teleop or any other method to control the Prius inside Gazebo.

Let DLIO run and estimate the trajectory in real time.

---

## **6 Stop the recording cleanly**

Before closing the simulation window:

* Press **SPACE** in the rosbag terminal → pauses
* Press **Ctrl + C** → saves and closes the bag

⚠️ Do *not* kill the simulation before stopping the bag, or the file may be corrupted.

---

## **7 Run DLIO evaluation**

Once the simulation is closed:

```bash
cd ros2_ws/src/my_world
python3 evaluate_dlio.py
```

This script will:

* Extract ground truth
* Extract DLIO results
* Format trajectories for EVO
* Run EVO analysis
* Generate performance metrics and plots







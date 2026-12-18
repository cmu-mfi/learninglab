#! /usr/bin/env python3
import sys
import os
import time
import threading
from kortex_api.autogen.client_stubs.BaseClientRpc import BaseClient
from kortex_api.autogen.client_stubs.BaseCyclicClientRpc import BaseCyclicClient
from kortex_api.autogen.messages import Base_pb2, BaseCyclic_pb2, Common_pb2

# ----------------------------------------------------------------
# Core Controller Class (Do not modify unless advanced)
# ----------------------------------------------------------------
class RobotController:
    def __init__(self, router):
        self.base = BaseClient(router)
        self.base_cyclic = BaseCyclicClient(router)
        self.timeout = 20
        self.last_action_success = True

    def _check_for_end_or_abort(self, e):
        """Internal callback for action notifications"""
        # --- TODO: Print out the event type and any relevant details. e.g. if the action ended or aborted ---
        # --- Hint: learn from examples/102-Movement_hgih_level and examples/000/Getting Started ---
        pass
       

    def move_cartesian(self, name, x, y, z, theta_x, theta_y, theta_z):
        """Moves the robot to an absolute Cartesian coordinate"""
        # --- TODO: move to a specific position. Hint: learn from examples/102-Movement_hgih_level ---
        # ---You can print out the actual position reached and the error compared to the goal here ---
      
        return True

    def control_gripper(self, position):
        """0.0 = Fully Open, 1.0 = Fully Closed"""
        # --- TODO: send a gripper command to open or close the gripper. Hint: learn from examples/106-Gripper_command ---
        pass

    def move_to_home(self):
        """Moves to the factory-defined Home position"""
        # action_type = Base_pb2.RequestedActionType()
        # action_type.action_type = Base_pb2.REACH_JOINT_ANGLES
        # action_list = self.base.ReadAllActions(action_type)
        # handle = next((a.handle for a in action_list.action_list if a.name == "Home"), None)
        
        # e = threading.Event()
        # notif = self.base.OnNotificationActionTopic(self._check_for_end_or_abort(e), Base_pb2.NotificationOptions())
        # self.base.ExecuteActionFromReference(handle)
        # e.wait(self.timeout)
        # self.base.Unsubscribe(notif)
        move_success = self.move_to_predefined_position("Home")

    def move_to_predefined_position(self, position_name):
        """Moves to a predefined position (e.g. Home, Packaging, Retract)"""
        print(f"\nMoving to predefined position: {position_name} ...")
        action_type = Base_pb2.RequestedActionType()
        action_type.action_type = Base_pb2.REACH_JOINT_ANGLES
        action_list = self.base.ReadAllActions(action_type)
        handle = None
        for action in action_list.action_list:
            if action.name == position_name:
                handle = action.handle

        if not handle:
            print(f"Error: Predefined action not found: {position_name}")
            return False

        e = threading.Event()
        notif = self.base.OnNotificationActionTopic(self.wait_for_action_end_or_abort(e), Base_pb2.NotificationOptions())
        self.base.ExecuteActionFromReference(handle)
        finished = e.wait(self.timeout)
        self.base.Unsubscribe(notif)
        return finished

# ----------------------------------------------------------------
# Main Task Logic (Student Section)
# ----------------------------------------------------------------
def main():
    # TODO: Ensure the path to 'utilities.py' is correct for your system
    sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
    import utilities
    args = utilities.parseConnectionArguments()

    # --- TODO: DEFINE YOUR COORDINATES ---
    # Use CoppeliaSim to find these values. Stay within robot reach!
    PICK_POS = []    
    PLACE_POS = [] 
    SAFE_Z_OFFSET = 0.15           # Height to lift above the table
    # Standard downward orientation (Roll=180, Pitch=0, Yaw=90)
    ORIENT = [180.0, 0.0, 90.0]    

    with utilities.DeviceConnection.createTcpConnection(args) as router:
        robot = RobotController(router)

        # STEP 1: Initialization
        print("Initializing...")
        robot.move_to_home()
        robot.control_gripper(0.0)

        # --- TODO: IMPLEMENT PICK SEQUENCE ---
        # 1. Move to 'Pick Above' (PICK_POS with SAFE_Z_OFFSET)
        # 2. Move down to 'Pick Approach' (PICK_POS)
        # 3. Close Gripper 
        # 4. Lift up (PICK_POS with SAFE_Z_OFFSET)
        
        # --- TODO: IMPLEMENT PLACE SEQUENCE ---
        # 1. Move to 'Place Above'
        # 2. Move down to 'Place Approach'
        # 3. Open Gripper
        # 4. Return to Home or Packaging position

        print("\nTask execution sequence finished.")

if __name__ == "__main__":
    main()
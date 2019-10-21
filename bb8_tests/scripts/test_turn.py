#! /usr/bin/env python

import rospy
from nav_msgs.msg import Odometry
from std_msgs.msg import Header
from gazebo_msgs.srv import GetModelState, GetModelStateRequest
from geometry_msgs.msg import Pose


class BB8Tests(object):

    def __init__(self):

        #odom_pub = rospy.Publisher('/cmd_vel', Pose)
        rospy.Subscriber("/odom", Odometry, self._odom_callback)
        # We will compare odometry values with the real simulation values
        self._model = GetModelStateRequest()
        self._model.model_name = 'bb_8'
        rospy.wait_for_service('/gazebo/get_model_state')
        self._get_model_srv = rospy.ServiceProxy('/gazebo/get_model_state', GetModelState)

    def _odom_callback(self,msg):

    def _get_odom(self):
        current_odom = None
        while current_odom is None and not rospy.is_shutdown():
            try:
                current_odom = rospy.wait_for_message("/odom", Odometry, timeout=1.0)
                rospy.logdebug("Current /odom READY=>" + str(current_odom))
            except:
                rospy.logerr("Current /odom not ready yet, retrying for getting joint_states")
        rospy.logdebug("ALL SYSTEMS READY")

        return current_odom


    def _compare_two_poses(self,pose1, pose2):
        """
        It compares to give Pose objects and tells the difference
        :param pose1:
        :param pose2:
        :return:
        """

        rospy.loginfo(pose1)
        rospy.loginfo(pose2)

        # TODO: return difference
        return None

    def test_turn(self):
        """
        This function tests the accuracy of bb8 odometry turning
        :return:
        """

        r = rospy.Rate(2)

        while not rospy.is_shutdown():
            result = self._get_model_srv(self._model)

            odom_now = self._get_odom()
            self._compare_two_poses(odom_now.pose.pose, result.pose)

            r.sleep()


if __name__ == "__main__":

    rospy.init_node('bb8_turn_test_node', log_level=rospy.DEBUG)


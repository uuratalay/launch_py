#!/usr/bin/env python3
"""Turtlesim kaplumbagasini daire cizdiren parametreli dugum.

Sabit lineer ve acisal hiz yayinlayinca kaplumbaga daire cizer;
yaricap = lineer_hiz / acisal_hiz.

Parametreler:
  lineer_hiz  (double, varsayilan 2.0)  -> ileri hiz
  acisal_hiz  (double, varsayilan 1.0)  -> donus hizi

Topic 'turtle1/cmd_vel' GORECELIDIR: dugum kt1 namespace'inde
calisirsa /kt1/turtle1/cmd_vel'e yayin yapar.
"""

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist


class DaireParam(Node):
    def __init__(self):
        super().__init__('daire_param')

        self.declare_parameter('lineer_hiz', 2.0)
        self.declare_parameter('acisal_hiz', 1.0)
        self.lineer = self.get_parameter('lineer_hiz').value
        self.acisal = self.get_parameter('acisal_hiz').value

        self.pub = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self._tik)

        self.get_logger().info(
            f'daire_param basladi -> lineer={self.lineer}, acisal={self.acisal}'
        )

    def _tik(self):
        msg = Twist()
        msg.linear.x = float(self.lineer)
        msg.angular.z = float(self.acisal)
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DaireParam()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()

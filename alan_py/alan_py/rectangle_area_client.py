import sys

import rclpy
from rclpy.node import Node
from rclpy.utilities import remove_ros_args

from alan_interfaces.srv import RectangleArea


class RectangleAreaClient(Node):
    def __init__(self):
        super().__init__('rectangle_area_client')
        self.cli = self.create_client(RectangleArea, 'rectangle_area')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servis bekleniyor: /rectangle_area ...')

    def send_request(self, width: float, height: float):
        request = RectangleArea.Request()
        request.width = width
        request.height = height
        future = self.cli.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        return future.result()


def main(args=None):
    cli_args = remove_ros_args(sys.argv if args is None else args)
    if len(cli_args) != 3:
        print('Kullanım: ros2 run alan_py alan_istemci <width> <height>')
        sys.exit(1)

    try:
        width = float(cli_args[1])
        height = float(cli_args[2])
    except ValueError:
        print('Hata: width ve height sayısal değer olmalıdır.')
        sys.exit(1)

    rclpy.init(args=args)
    client = RectangleAreaClient()
    try:
        response = client.send_request(width, height)
        if response is None:
            client.get_logger().error('Servis çağrısı yanıt döndürmedi.')
            sys.exit(1)

        if response.success:
            client.get_logger().info(
                f'Sonuç -> width={width}, height={height} => '
                f'area={response.area}, success={response.success}'
            )
        else:
            client.get_logger().warn(
                f'İstek reddedildi (negatif değer) -> width={width}, height={height} => '
                f'area={response.area}, success={response.success}'
            )
    finally:
        client.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node

from alan_interfaces.srv import RectangleArea


class RectangleAreaServer(Node):
    def __init__(self):
        super().__init__('rectangle_area_server')
        self.srv = self.create_service(
            RectangleArea,
            'rectangle_area',
            self.handle_rectangle_area,
        )
        self.get_logger().info('RectangleArea servisi hazır: /rectangle_area')

    def handle_rectangle_area(self, request, response):
        if request.width < 0.0 or request.height < 0.0:
            response.area = 0.0
            response.success = False
            self.get_logger().warn(
                f'Negatif değer reddedildi -> width={request.width}, '
                f'height={request.height} | area={response.area}, success={response.success}'
            )
        else:
            response.area = float(request.width * request.height)
            response.success = True
            self.get_logger().info(
                f'İstek alındı -> width={request.width}, height={request.height} '
                f'| area={response.area}, success={response.success}'
            )
        return response


def main(args=None):
    rclpy.init(args=args)
    node = RectangleAreaServer()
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

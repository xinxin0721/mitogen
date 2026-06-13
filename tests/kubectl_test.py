import os

import testlib


class ConstructorTest(testlib.RouterMixin, testlib.TestCase):
    kubectl_path = testlib.data_path('stubs/stub-kubectl.py')

    def test_okay(self):
        context = self.router.kubectl(
            pod='pod_name',
            kubectl_path=self.kubectl_path
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.kubectl_path,
            'exec', '-it', 'pod_name',
            '--',
            stream.conn.options.python_path,
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_with_container(self):
        context = self.router.kubectl(
            pod='pod_name',
            container='worker',
            kubectl_path=self.kubectl_path,
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.kubectl_path,
            'exec', '-it', 'pod_name',
            '-c', 'worker',
            '--',
            stream.conn.options.python_path,
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_with_kubectl_args(self):
        context = self.router.kubectl(
            pod='pod_name',
            kubectl_path=self.kubectl_path,
            kubectl_args=['-n', 'prod'],
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.kubectl_path,
            '-n', 'prod',
            'exec', '-it', 'pod_name',
            '--',
            stream.conn.options.python_path,
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_with_container_and_kubectl_args(self):
        context = self.router.kubectl(
            pod='pod_name',
            container='worker',
            kubectl_path=self.kubectl_path,
            kubectl_args=['-n', 'prod'],
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.kubectl_path,
            '-n', 'prod',
            'exec', '-it', 'pod_name',
            '-c', 'worker',
            '--',
            stream.conn.options.python_path,
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

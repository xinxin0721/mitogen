import os

import testlib


class ConstructorTest(testlib.RouterMixin, testlib.TestCase):
    stub_path = testlib.data_path('stubs/stub-podman.py')

    def test_container(self):
        context = self.router.podman(
            container='container_name',
            podman_path=self.stub_path,
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.stub_path,
            'exec',
            '--interactive',
            '--',
            'container_name',
            stream.conn.options.python_path
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_container_username(self):
        context = self.router.podman(
            container='container_name',
            podman_path=self.stub_path,
            username='some_user',
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.stub_path,
            'exec',
            '--user=some_user',
            '--interactive',
            '--',
            'container_name',
            stream.conn.options.python_path
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_image(self):
        context = self.router.podman(
            image='fedora:latest',
            podman_path=self.stub_path,
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.stub_path,
            'run',
            '--interactive',
            '--rm',
            'fedora:latest',
            stream.conn.options.python_path
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_image_username(self):
        context = self.router.podman(
            image='fedora:latest',
            podman_path=self.stub_path,
            username='some_user',
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            self.stub_path,
            'run',
            '--interactive',
            '--user=some_user',
            '--rm',
            'fedora:latest',
            stream.conn.options.python_path
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

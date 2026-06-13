import os

import testlib


class ConstructorTest(testlib.RouterMixin, testlib.TestCase):
    def test_okay(self):
        docker_path = testlib.data_path('stubs/stub-docker.py')
        context = self.router.docker(
            container='container_name',
            docker_path=docker_path,
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            docker_path,
            'exec',
            '--interactive',
            '--',
            'container_name',
            stream.conn.options.python_path,
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_container_name_leading_dash(self):
        """Container name starting with '-' must not be parsed as an option,
        because '--' separates docker-exec flags from the container name."""
        docker_path = testlib.data_path('stubs/stub-docker.py')
        context = self.router.docker(
            container='-prod',
            docker_path=docker_path,
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            docker_path,
            'exec',
            '--interactive',
            '--',
            '-prod',
            stream.conn.options.python_path,
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

    def test_username(self):
        """username parameter must generate --user=<name> before '--'."""
        docker_path = testlib.data_path('stubs/stub-docker.py')
        context = self.router.docker(
            container='container_name',
            docker_path=docker_path,
            username='some_user',
        )
        stream = self.router.stream_by_id(context.context_id)

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        expected_call = [
            docker_path,
            'exec',
            '--interactive',
            '--user=some_user',
            '--',
            'container_name',
            stream.conn.options.python_path,
        ]
        self.assertEqual(argv[:len(expected_call)], expected_call)

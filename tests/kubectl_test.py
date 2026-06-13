import os

import testlib


class ConstructorTest(testlib.RouterMixin, testlib.TestCase):
    kubectl_path = testlib.data_path('stubs/stub-kubectl.py')

    def test_okay(self):
        context = self.router.kubectl(
            pod='pod_name',
            kubectl_path=self.kubectl_path
        )

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        self.assertEqual(argv[0], self.kubectl_path)
        self.assertEqual(argv[1], 'exec')
        self.assertEqual(argv[2], '-it')
        self.assertEqual(argv[3], 'pod_name')

    def test_container(self):
        context = self.router.kubectl(
            pod='pod_name',
            container='worker',
            kubectl_path=self.kubectl_path
        )

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        self.assertEqual(argv[0], self.kubectl_path)
        self.assertEqual(argv[1], 'exec')
        self.assertEqual(argv[2], '-it')
        self.assertEqual(argv[3], 'pod_name')
        self.assertEqual(argv[4], '-c')
        self.assertEqual(argv[5], 'worker')

    def test_no_container(self):
        context = self.router.kubectl(
            pod='pod_name',
            kubectl_path=self.kubectl_path
        )

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        # Only check kubectl args before the '--' separator; '-c' after
        # '--' belongs to the python boot command, not kubectl.
        kubectl_argv = argv[:argv.index('--')]
        self.assertNotIn('-c', kubectl_argv)

    def test_kubectl_args_with_container(self):
        context = self.router.kubectl(
            pod='pod_name',
            container='worker',
            kubectl_path=self.kubectl_path,
            kubectl_args=['-n', 'prod']
        )

        argv = eval(context.call(os.getenv, 'ORIGINAL_ARGV'))
        self.assertEqual(argv[0], self.kubectl_path)
        self.assertEqual(argv[1], '-n')
        self.assertEqual(argv[2], 'prod')
        self.assertEqual(argv[3], 'exec')
        self.assertEqual(argv[4], '-it')
        self.assertEqual(argv[5], 'pod_name')
        self.assertEqual(argv[6], '-c')
        self.assertEqual(argv[7], 'worker')

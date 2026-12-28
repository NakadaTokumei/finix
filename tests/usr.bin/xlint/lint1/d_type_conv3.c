/* Flag information-losing type conversion in argument lists */

int f(unsigned int);

void
should_fail(void)
{

	f(0x7fffffffffffffffLL);
}

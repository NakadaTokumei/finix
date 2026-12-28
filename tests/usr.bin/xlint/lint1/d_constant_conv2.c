/* Flag information-losing constant conversion in argument lists */

int f(unsigned int);

void
should_fail(void)
{
	f(2.1);
}

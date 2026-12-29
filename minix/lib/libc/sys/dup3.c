#include <sys/cdefs.h>
#include "namespace.h"
#include <lib.h>

#include <errno.h>
#include <fcntl.h>
#include <unistd.h>

int
dup3(int oldfd, int newfd, int flags)
{
	int fl;

	if (oldfd == newfd) {
		errno = EINVAL;
		return -1;
	}
	if ((flags & ~(O_CLOEXEC | O_NONBLOCK)) != 0) {
		errno = EINVAL;
		return -1;
	}
	if (dup2(oldfd, newfd) == -1)
		return -1;
	if (flags & O_CLOEXEC) {
		if (fcntl(newfd, F_SETFD, FD_CLOEXEC) == -1) {
			int serrno = errno;
			(void)close(newfd);
			errno = serrno;
			return -1;
		}
	}
	if (flags & O_NONBLOCK) {
		fl = fcntl(newfd, F_GETFL);
		if (fl == -1 || fcntl(newfd, F_SETFL, fl | O_NONBLOCK) == -1) {
			int serrno = errno;
			(void)close(newfd);
			errno = serrno;
			return -1;
		}
	}
	return newfd;
}
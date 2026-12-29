#include <sys/cdefs.h>
#include "namespace.h"
#include <lib.h>

#include <errno.h>
#include <time.h>

int
clock_nanosleep(clockid_t clock_id, int flags,
    const struct timespec *rqtp, struct timespec *rmtp)
{
	struct timespec now, rel;
	int serrno, r;

	if (clock_id != CLOCK_REALTIME && clock_id != CLOCK_MONOTONIC)
		return EINVAL;
	if ((flags & ~TIMER_ABSTIME) != 0)
		return EINVAL;
	if (rqtp == NULL)
		return EFAULT;
	if (rqtp->tv_sec < 0 || rqtp->tv_nsec < 0 ||
	    rqtp->tv_nsec >= 1000000000L)
		return EINVAL;

	if (flags & TIMER_ABSTIME) {
		serrno = errno;
		if (clock_gettime(clock_id, &now) == -1) {
			r = errno;
			errno = serrno;
			return r;
		}
		errno = serrno;
		rel.tv_sec = rqtp->tv_sec - now.tv_sec;
		rel.tv_nsec = rqtp->tv_nsec - now.tv_nsec;
		if (rel.tv_nsec < 0) {
			rel.tv_sec -= 1;
			rel.tv_nsec += 1000000000L;
		}
		if (rel.tv_sec < 0 || (rel.tv_sec == 0 && rel.tv_nsec == 0))
			return 0;
		rqtp = &rel;
		rmtp = NULL;
	}

	serrno = errno;
	if (nanosleep(rqtp, rmtp) == -1) {
		r = errno;
		errno = serrno;
		return r;
	}
	errno = serrno;
	return 0;
}